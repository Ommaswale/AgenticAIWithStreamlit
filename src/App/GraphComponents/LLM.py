from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
from langchain_groq import ChatGroq
from src.utils.logging_utils import trace

class LLM:
    @trace
    def get_llm(self):
        model = st.session_state.selected_llm
        llm = ChatGroq(model=model)
        return llm