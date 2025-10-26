from src.App.GraphComponents.LLM import LLM
from typing_extensions import List
from src.App.GraphComponents.States import AINewsState, NewsDocument
from tavily import TavilyClient
from src.utils.logging_utils import trace

class FetchNews:
    def __init__(self):
        self.client = TavilyClient()

    @trace
    def __call__(self, state: AINewsState):
        query = self.build_query(state['timeframe'])
        response = self.client.search(query, max_results=20)
        results = response.get('results', [])
        docs: List[NewsDocument] = []

        for r in results:
            docs.append(
                {
                    "title": r.get("title", "Untitled"),
                    "content": r.get("content", ""),
                    "date": r.get("published_date", "Unknown"),
                    "url": r.get("url", "")
                }
            )
        
        state['documents']=docs
        return state
    
    @staticmethod
    @trace
    def build_query(timeframe: str):
        tf_map = {
            "Daily": "past 24 hours",
            "Weekly": "past week",
            "Monthly": "past month",
            "Year": "past year"
        }
        return f"Latest global news in politics, economy, finance and technology from the {tf_map.get(timeframe, 'recent period')}"

class PerArticleSummarizer:
    def __init__(self):
        self.llm = LLM().get_llm()
    
    @trace
    def __call__(self, state: AINewsState):
        summaries = []
        for doc in state['documents']:
            prompt = f"""
                Summarize this article in 2-3 sentences.
                Title: {doc['title']}
                Date: {doc['date']}
                URL: {doc['url']}
                Content: {doc['content']}
                """
            response = self.llm.invoke(prompt)
            summaries.append(
                f"Title: {doc['title']}\nDate: {doc['date']}\nURL: {doc['url']}\nSummary: {response.content}"
            )
        
        state['per_article_summaries'] = summaries
        return state
    
class Synthesizer:
    def __init__(self):
        self.llm = LLM().get_llm()
    
    @trace
    def __call__(self, state: AINewsState):
        joined_summaries = "\n\n".join(state['per_article_summaries'])
        prompt = f"""
            You are a news analyst. Here are {state['timeframe']} of per article summaries:

            {joined_summaries}

            Please synthesize them into a section wise summary containing points instead of paragraph, and include URL as source and Date:
            - Politics
            - Economy
            - Finance
            - Technology

            """
        response = self.llm.invoke(prompt)
        state['summary'] = response.content
        return state