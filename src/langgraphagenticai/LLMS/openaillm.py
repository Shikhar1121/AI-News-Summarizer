import os
import streamlit as st
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

class OpenAILLM:
    def __init__(self,user_contols_input):
        self.user_controls_input=user_contols_input
        

    def get_llm_model(self):
        load_dotenv()
        try:
            open_ai_api_key=os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
            selected_openai_model= "gpt-5.1-2025-11-13"
            if open_ai_api_key=='' and os.environ["OPENAI_API_KEY"] =='':
                st.error("Please Enter the Open AI API KEY")

            llm=ChatOpenAI(api_key=open_ai_api_key,model=selected_openai_model)

        except Exception as e:
            raise ValueError(f"Error Ocuured With Exception : {e}")
        return llm