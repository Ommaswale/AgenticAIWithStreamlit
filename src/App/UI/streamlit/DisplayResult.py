from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
import streamlit as st
from src.utils.logging_utils import trace

class DisplayResult:
    @trace
    def display_result(self):
        graph = st.session_state.graph
        selected_usecase = st.session_state.selected_usecase

        if selected_usecase == 'Chatbot':
            user_message = st.session_state.user_message
            st.session_state.messages.append(HumanMessage(content=user_message))
            with st.spinner("Thinking..."):
                try:
                    result = graph.invoke({'messages': st.session_state.messages})
                    ai_response = result['messages'][-1].content
                    st.session_state.messages.append(AIMessage(content=ai_response))
                except Exception as e:
                    st.error(f"Exception: {e}")
                    return
                
            for msg in st.session_state.messages:
                if isinstance(msg, HumanMessage):
                    st.markdown(f"You: {msg.content}")
                elif isinstance(msg, AIMessage):
                    st.markdown(f"AI: {msg.content}")
        
        if selected_usecase == "AI News":
            timeframe = st.session_state.timeframe
            with st.spinner("Fetching News..."):
                try:
                    result = graph.invoke({'timeframe': timeframe})
                    st.markdown(result['summary'], unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Exception: {e}")
                    return
        