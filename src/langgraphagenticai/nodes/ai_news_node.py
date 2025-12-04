from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
import json
import streamlit as st

class AINewsNode:
    def __init__(self, llm):
        """
        Initialize the AINewsNode with API keys from .env
        """
        load_dotenv()
        tavily_api_key = st.secrets["TAVILY_API_KEY"] if "TAVILY_API_KEY" in st.secrets else os.getenv("TAVILY_API_KEY")
        if not tavily_api_key:
            raise ValueError("TAVILY_API_KEY not found in .env file")
        
        self.tavily = TavilyClient(api_key=tavily_api_key)
        self.llm = llm
        self.state = {}
        
        # Create AINews folder if it doesn't exist
        self.news_folder = "./AINews"
        if not os.path.exists(self.news_folder):
            os.makedirs(self.news_folder)
            print(f"Created folder: {self.news_folder}")

    def fetch_news(self, state: dict) -> dict:
        """
        Fetch news based on filters.
        """
        # Parse JSON string back to dict
        filters_str = state['messages'][0].content
        filters = json.loads(filters_str)
        
        country = filters['country']
        topic = filters['topic']
        frequency = filters['timeframe'].lower()
        
        self.state['filters'] = filters
        
        time_range_map = {'daily': 'd', 'weekly': 'w', 'monthly': 'm'}
        days_map = {'daily': 1, 'weekly': 7, 'monthly': 30}

        # Build search query based on filters
        query = f"{topic} news in {country}"

        response = self.tavily.search(
            query=query,
            topic="news",
            time_range=time_range_map[frequency],
            include_answer="advanced",
            max_results=20,
            days=days_map[frequency],
        )

        state['news_data'] = response.get('results', [])
        self.state['news_data'] = state['news_data']
        return state
    
    def summarize_news(self, state: dict) -> dict:
        """
        Summarize the fetched news using an LLM.
        """
        news_items = self.state['news_data']
        filters = self.state['filters']

        prompt_template = ChatPromptTemplate.from_messages([
            ("system", f"""Summarize {filters['topic']} news articles from {filters['country']} into markdown format. 
            For each item include:
            - Date in **YYYY-MM-DD** format in IST timezone
            - Concise sentences summary from latest news
            - Sort news by date wise (latest first)
            - Source URL as link
            Use format:
            ### [Date]
            - [Summary](URL)"""),
            ("user", "Articles:\n{articles}")
        ])

        articles_str = "\n\n".join([
            f"Content: {item.get('content', '')}\nURL: {item.get('url', '')}\nDate: {item.get('published_date', '')}"
            for item in news_items
        ])

        response = self.llm.invoke(prompt_template.format(articles=articles_str))
        state['summary'] = response.content
        self.state['summary'] = state['summary']
        return self.state
    
    def save_result(self, state):
        filters = self.state['filters']
        summary = self.state['summary']
        
        # Create filename with filters
        filename = os.path.join(self.news_folder, f"{filters['country']}_{filters['topic']}_{filters['timeframe']}_summary.md")
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# {filters['topic']} News - {filters['country']} ({filters['timeframe'].capitalize()})\n\n")
            f.write(summary)
        
        self.state['filename'] = filename
        print(f"News saved to: {filename}")
        return self.state