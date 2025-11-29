import os
import streamlit as st
from langchain_openai import ChatOpenAI

class GroqLLM:
    def __init__(self,user_contols_input):
        self.user_controls_input=user_contols_input

    def get_llm_model(self):
        try:
            open_ai_api_key=self.user_controls_input["OPEN_AI_API_KEY"]
            selected_openai_model=self.user_controls_input["selected_open_ai_model"]
            if open_ai_api_key=='' and os.environ["OPEN_AI_API_KEY"] =='':
                st.error("Please Enter the Open AI API KEY")

            llm=ChatOpenAI(api_key=open_ai_api_key,model=selected_openai_model)

        except Exception as e:
            raise ValueError(f"Error Ocuured With Exception : {e}")
        return llm