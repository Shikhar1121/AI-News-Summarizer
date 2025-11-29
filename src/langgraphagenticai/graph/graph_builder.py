from langgraph.graph import StateGraph
from src.langgraphagenticai.state.state import State
from langgraph.graph import START,END
from src.langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode
from src.langgraphagenticai.tools.search_tool import get_tools,create_tool_node
from langgraph.prebuilt import tools_condition,ToolNode
from src.langgraphagenticai.nodes.chatbot_with_Tool_node import ChatbotWithToolNode
from src.langgraphagenticai.nodes.ai_news_node import AINewsNode


class GraphBuilder:
    def __init__(self,model):
        self.llm=model
        self.graph_builder=StateGraph(State)

    

    def ai_news_builder_graph(self):

        ai_news_node = AINewsNode(self.llm)

        self.graph_builder.add_node("fetch_ai_news",ai_news_node.fetch_ai_news)
        self.graph_builder.add_node("summarize_news" , ai_news_node.summarize_news)
        self.graph_builder.add_node("save_news", ai_news_node.save_news )


        self.graph_builder.set_entry_point("fetch_ai_news")
        self.graph_builder.add_edge("fetch_ai_news","summarize_news")
        self.graph_builder.add_edge("summarize_news","save_news")
        self.graph_builder.add_edge("save_news",END)
       



    def setup_graph(self, usecase: str):
        """
        Sets up the graph for the selected use case.
        """
        
        if usecase == "AI News":
            self.ai_news_builder_graph()

        return self.graph_builder.compile()
