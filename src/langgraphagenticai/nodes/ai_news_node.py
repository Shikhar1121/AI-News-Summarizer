from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate


class AINewsNode:
    def __init__(self, llm):
        self.tavily = TavilyClient()
        self.llm = llm
        self.state = {}


    def fetch_ai_news(self, state : dict)-> dict:
        """
        Fetches the latest AI news based on the specified time frame.
        Args:
            state (dict): The current state containing the timeframe information.
        Returns:
            dict: Updated state with fetched news articles.
        """
        frequency = state['messages'][0].content.lower()
        self.state['frequency'] = frequency
        time_range_map = {'daily': 'd', 'weekly': 'w', 'monthly': 'm', 'yearly': 'y'}
        days_map  = {'daily': 1, 'weekly': 7, 'monthly': 30, 'yearly': 365}

        response = self.tavily.search(
            query="Top artificial intelligence(AI) news in the world and India",
            topic="news",
            time_range=time_range_map.get(frequency),
            include_answer="advanced",
            max_results=20,
            days=days_map[frequency]
        )


        state['news_articles'] = response.get('results', [])
        self.state['news_articles'] = state['news_articles']
        return state
    

    def summarize_news(self, state: dict) -> dict:
        """
        Summarizes the fetched news articles using the provided LLM.
        Args:
            state (dict): The current state containing news articles.
        Returns:
            dict: Updated state with summarized news.
        """
        news_articles = self.state.get('news_articles', [])
        summaries = []

        prompt_template = ChatPromptTemplate.from_messages([
            ("system" , """Summarize the provided news articles into clean Markdown. 
            For each article, follow these rules strictly:

            - Convert the article's published date to **YYYY-MM-DD** in **IST timezone**.
            - Sort all articles by date (latest first).
            - Write a **concise 1 to 2 sentences factual summary**. No opinions. No extra info.
            - Include the source URL as a Markdown link.
            - Do NOT hallucinate missing details. If data is missing, state “Insufficient data”.

            Format for each article:
            ### {DATE}
            - {SUMMARY} ([Source]({URL}"""),
            ("user", "Articles:\n{article}")
            ])

        articles_str = "\n\n".join([
            f"Content : {item.get('content', '')}\nURL : {item.get('url', '')}\nPublished At : {item.get('published_at', '')}" 
                for item in news_articles
             ])
        
        response = self.llm.invoke(prompt_template.format_messages(article=articles_str))
        state['summarized_news'] = response.content
        self.state['summarized_news'] = state['summarized_news']
        return self.state
    

    def save_news(self, state):
        frequency = self.state['frequency']
        summary = self.state['summarized_news']
        filename = f"./AINews/{frequency}_summary.md"
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"# {frequency.capitalize()} AI News Summary\n\n")
            file.write(summary)
        self.state['filename'] = filename
        return self.state