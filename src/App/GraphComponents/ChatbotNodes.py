from src.App.GraphComponents.States import ChatbotState
from src.App.GraphComponents.LLM import LLM
from langchain_core.prompts import ChatPromptTemplate
from src.utils.logging_utils import trace

class Chatbot:
    def __init__(self):
        self.llm = LLM().get_llm()
    
    @trace
    def __call__(self, state: ChatbotState):
        prompt = ChatPromptTemplate.from_messages(
            [
                ('system', 'You are a helpful assistant that will answer the questions'),
                ('placeholder', '{messages}')
            ]
        )

        chain = prompt | self.llm
        response = chain.invoke({'messages': state['messages']})
        return {'messages': [response]}