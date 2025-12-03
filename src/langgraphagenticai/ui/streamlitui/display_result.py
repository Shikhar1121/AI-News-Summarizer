import streamlit as st
import json

class DisplayResultStreamlit:
    def __init__(self, usecase, graph, filters):
        self.usecase = usecase
        self.graph = graph
        self.filters = filters

    def display_result_on_ui(self):
        filters = self.filters
        with st.spinner("Fetching and summarizing news... ⏳"):
            # Convert filters to JSON string for message content
            result = self.graph.invoke({
                "messages": [{"role": "user", "content": json.dumps(filters)}]
            })
            try:
                filename = f"{filters['country']}_{filters['topic']}_{filters['timeframe']}_summary.md"
                AI_NEWS_PATH = f"./AINews/{filename}"
                
                with open(AI_NEWS_PATH, "r", encoding='utf-8') as file:
                    markdown_content = file.read()

                st.markdown(markdown_content, unsafe_allow_html=True)
            except FileNotFoundError:
                st.error(f"File not found: {AI_NEWS_PATH}")
            except Exception as e:
                st.error(f"Error: {str(e)}")