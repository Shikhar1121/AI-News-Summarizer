import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from src.langgraphagenticai.ui.uiconfigfile import Config
import streamlit as st

class OpenAILLM:
    def __init__(self):
        load_dotenv()
        self.config = Config()

    def get_llm_model(self):
        try:
            openai_api_key = st.secrets["OPENAI_API_KEY"] if "OPENAI_API_KEY" in st.secrets else os.getenv("OPENAI_API_KEY")
            # Get model from config file
            selected_openai_model = self.config.get_openai_model()
            
            if not openai_api_key:
                raise ValueError("OPENAI_API_KEY not found in .env file")

            llm = ChatOpenAI(api_key=openai_api_key, model=selected_openai_model)

        except Exception as e:
            raise ValueError(f"Error occurred: {e}")
        return llm