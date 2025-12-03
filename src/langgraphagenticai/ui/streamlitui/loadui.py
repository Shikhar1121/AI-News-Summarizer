import streamlit as st
from src.langgraphagenticai.ui.uiconfigfile import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.filters = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title="📰 " + self.config.get_page_title(), layout="wide")
        st.header("📰 " + self.config.get_page_title())
        
        # Initialize session state
        if 'IsFetchButtonClicked' not in st.session_state:
            st.session_state.IsFetchButtonClicked = False
        
        with st.sidebar:
            st.header("🔍 News Filters")
            
            # Continent Selection
            continents = self.config.get_continents()
            selected_continent = st.selectbox(
                "🌍 Select Continent",
                continents,
                index=0
            )
            
            # Country Selection (based on continent)
            countries = self.config.get_countries_by_continent(selected_continent)
            selected_country = st.selectbox(
                "🗺️ Select Country",
                countries,
                index=0
            )
            
            # Topic Selection
            topics = self.config.get_topics()
            selected_topic = st.selectbox(
                "📋 Select Topic",
                topics,
                index=0
            )
            
            # Timeline Selection
            timeframe_options = self.config.get_timeframe_options()
            selected_timeframe = st.selectbox(
                "📅 Select Time Frame",
                timeframe_options,
                index=0
            )
            
            st.markdown("---")
            
            # Fetch Button
            if st.button("🔍 Fetch Latest News", use_container_width=True):
                st.session_state.IsFetchButtonClicked = True
                st.session_state.filters = {
                    'continent': selected_continent,
                    'country': selected_country,
                    'topic': selected_topic,
                    'timeframe': selected_timeframe
                }
        
        return st.session_state.get('filters', None)