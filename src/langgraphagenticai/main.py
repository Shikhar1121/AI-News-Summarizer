import streamlit as st
from src.langgraphagenticai.ui.streamlitui.loadui import LoadStreamlitUI
from src.langgraphagenticai.LLMS.openaillm import OpenAILLM
from src.langgraphagenticai.graph.graph_builder import GraphBuilder
from src.langgraphagenticai.ui.streamlitui.display_result import DisplayResultStreamlit

def load_langgraph_agenticai_app():
    """
    AI News application with Streamlit UI.
    """
    ui = LoadStreamlitUI()
    filters = ui.load_streamlit_ui()
    
    if st.session_state.get('IsFetchButtonClicked', False):
        
        try:
            obj_llm_config = OpenAILLM()
            model = obj_llm_config.get_llm_model()

            if not model:
                st.error("Error: LLM model initialization failed")
                return
            
            graph_builder = GraphBuilder(model)
            graph = graph_builder.ai_news_builder_graph()
            
            DisplayResultStreamlit("AI News", graph, filters).display_result_on_ui()
            
            # Reset button state after processing
            st.session_state.IsFetchButtonClicked = False
            
        except Exception as e:
            st.error(f"Error: {e}")
            return