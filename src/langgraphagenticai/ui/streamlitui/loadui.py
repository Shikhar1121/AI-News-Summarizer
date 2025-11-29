# Replace the existing load_streamlit_ui method with this implementation
import streamlit as st
import os
from dotenv import load_dotenv

from src.langgraphagenticai.ui.uiconfigfile import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        # load .env into environment (if present)
        load_dotenv()  # will be no-op if no .env present

        st.set_page_config(page_title="🤖 " + self.config.get_page_title(), layout="wide")
        st.header("🤖 " + self.config.get_page_title())

        # initialize session state defaults
        if "timeframe" not in st.session_state:
            st.session_state.timeframe = ""
        if "IsFechNewsClicked" not in st.session_state:
            st.session_state.IsFechNewsClicked = True

        # Read keys from environment and push to session_state so rest of app finds them
        openai_key = os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") or ""
        tavily_key = os.getenv("TAVILY_API_KEY") or ""

        # store in os.environ and session_state (so other modules using os.environ or st.session_state see them)
        if openai_key:
            os.environ["OPENAI_API_KEY"] = openai_key
            st.session_state["OPENAI_API_KEY"] = openai_key
        else:
            st.session_state["OPENAI_API_KEY"] = ""

        if tavily_key:
            os.environ["TAVILY_API_KEY"] = tavily_key
            st.session_state["TAVILY_API_KEY"] = tavily_key
        else:
            st.session_state["TAVILY_API_KEY"] = ""

        # Minimal in-memory controls so downstream code still has expected keys
        llm_options = self.config.get_llm_options()
        usecase_options = self.config.get_usecase_options()

        # Set sensible defaults (do not show selection controls in sidebar)
        # <-- adjust default if needed
        self.user_controls["selected_llm"] = llm_options[0] if llm_options else "OpenAI"
        self.user_controls["selected_usecase"] = "AI News" if "AI News" in usecase_options else (usecase_options[0] if usecase_options else "")

        # Show key warnings on main area (not in sidebar)
        if not st.session_state["OPENAI_API_KEY"]:
            st.warning("⚠️ OPENAI_API_KEY not found in environment. Put it in your .env or export it to the environment.")
        if self.user_controls["selected_usecase"] == "AI News" and not st.session_state["TAVILY_API_KEY"]:
            st.warning("⚠️ TAVILY_API_KEY not found in environment. Put it in your .env or export it to the environment. (Required for AI News)")

        # --- Sidebar: only timeframe selection and Fetch button ---
        with st.sidebar:
            timeFrame = st.selectbox("Select Time Frame", ["Daily", "Weekly", "Monthly", "Yearly"], index=0)

            if st.button("Fetch Latest AI News", use_container_width=True):
                st.session_state.IsFechNewsClicked = True
                st.session_state.timeframe = timeFrame
                # also store the same in this instance for immediate return/use
                self.user_controls["timeframe"] = timeFrame

        # return the controls dictionary for downstream usage
        return self.user_controls
