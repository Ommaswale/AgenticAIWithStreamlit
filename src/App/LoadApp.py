from src.App.UI.streamlit.DisplayResult import DisplayResult
from src.App.UI.streamlit.LoadUI import LoadUI
import streamlit as st
from src.utils.logging_utils import trace

class LoadApp:
    @trace
    def load_app(self):
        if 'messages' not in st.session_state:
            st.session_state.messages = []
        if 'timeframe' not in st.session_state:
            st.session_state.timeframe = None
        if 'graph' not in st.session_state:
            st.session_state.graph = None
        if 'user_message' not in st.session_state:
            st.session_state.user_message = None
        if 'selected_usecase' not in st.session_state:
            st.session_state.selected_usecase = None
        if 'selected_llm' not in st.session_state:
            st.session_state.selected_llm = None
        if 'load_ainews' not in st.session_state:
            st.session_state.load_ainews = None

        LoadUI().load_ui()

        if st.session_state.selected_usecase == 'Chatbot':
            st.session_state.user_message = st.chat_input("Enter your message: ")

        if st.session_state.selected_usecase == "Chatbot":
            if st.session_state.user_message and st.session_state.graph and st.session_state.load_chatbot:
                try:
                    DisplayResult().display_result()
                except Exception as e:
                    st.error(f"Exception: {e}")
                    return
        elif st.session_state.selected_usecase == "AI News":
            if st.session_state.load_ainews and st.session_state.graph:
                try:
                    DisplayResult().display_result()
                except Exception as e:
                    st.error(f"Exception: {e}")
                    return

