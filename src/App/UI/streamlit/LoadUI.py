from src.App.GraphBuilder.GraphBuilder import GraphBuilder
import os
from src.App.UI.config import Config
import streamlit as st
from src.utils.logging_utils import trace

class LoadUI:
    def __init__(self):
        self.config = Config()
        self.controls = {}
    
    @trace
    def load_ui(self):
        st.set_page_config(
            page_title = self.config.get_page_title(),
            layout = 'wide'
        )

        st.header(self.config.get_page_title())

        with st.sidebar:
            llms = self.config.get_llm_options()
            usecases = self.config.get_usecase_options()

            self.controls['SELECTED_USECASE'] = st.selectbox('Select Usecase', usecases)
            self.controls['SELECTED_LLM'] = st.selectbox('Select LLM', llms)

            if self.controls['SELECTED_LLM'] != '--select llm--':
                self.controls['GROQ_API_KEY'] = st.text_input('Groq API Key', type='password')

            if self.controls['SELECTED_USECASE'] == 'Chatbot':
                st.session_state.load_ainews = None
                if st.button("Load Chatbot", use_container_width=True):
                    if self.controls['GROQ_API_KEY'] == '':
                        st.error("Plese enter Groq API key")
                        return
                    if self.controls['SELECTED_LLM'] == '--select llm--':
                        st.error("Please select a LLM model")
                        return
                    
                    self.ResetStates()
                    st.session_state.selected_usecase = self.controls['SELECTED_USECASE']
                    st.session_state.selected_llm = self.controls['SELECTED_LLM']
                    os.environ['GROQ_API_KEY'] = self.controls['GROQ_API_KEY']
                    st.session_state.graph = GraphBuilder().build_graph()
                    st.session_state.load_chatbot = True
            
            if self.controls['SELECTED_USECASE'] == 'AI News':
                st.session_state.load_chatbot = None
                self.controls['TAVILY_API_KEY'] = st.text_input('Tavily API key', type='password')

                st.subheader("AI News Explorer")

                with st.sidebar:
                    self.controls['TIMEFRAME'] = st.selectbox("Select time frame", ['Daily', 'Weekly', 'Monthly', 'Year'])
                    st.session_state.timeframe = self.controls['TIMEFRAME']

                if st.button("Fetch News", use_container_width=True):
                    if self.controls['TAVILY_API_KEY'] == '':
                        st.error("Please enter Tavily API key for web search")
                        return
                    if self.controls['SELECTED_LLM'] == '--select llm--':
                        st.error("Please select a LLM model")
                        return
                    
                    self.ResetStates()
                    st.session_state.selected_usecase = self.controls['SELECTED_USECASE']
                    st.session_state.selected_llm = self.controls['SELECTED_LLM']
                    os.environ['GROQ_API_KEY'] = self.controls['GROQ_API_KEY']
                    os.environ['TAVILY_API_KEY'] = self.controls['TAVILY_API_KEY']
                    st.session_state.graph = GraphBuilder().build_graph()
                    st.session_state.load_ainews = True

    @staticmethod
    @trace
    def ResetStates():
        st.session_state.messages = []
        st.session_state.user_message = None
        st.session_state.graph = None
        st.session_state.timeframe = None
        st.session_state.selected_usecase = None
        st.session_state.selected_llm = None
        st.session_state.load_ainews = None
        st.session_state.load_chatbot = None