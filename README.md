# 📰 AI News Explorer

An intelligent news aggregation and summarization application that fetches, summarizes, and presents the latest news articles based on user-defined filters using LangGraph, OpenAI, and Streamlit.

## 🌟 Features

- **Multi-dimensional Filtering**: Filter news by continent, country, topic, and timeframe
- **AI-Powered Summarization**: Leverages OpenAI's GPT models to generate concise, well-structured news summaries
- **Real-time News Fetching**: Uses Tavily API to retrieve the latest news articles
- **Interactive UI**: Clean, intuitive Streamlit interface with sidebar controls
- **Automated Workflow**: Built with LangGraph for stateful, multi-step AI agent workflows
- **Markdown Export**: Automatically saves summaries as markdown files for easy reference

## 🗂️ Supported Categories

### Continents & Countries
- **Asia**: India, China, Japan, Singapore, South Korea
- **Europe**: Germany, United Kingdom, France, Italy, Spain
- **North America**: United States, Canada, Mexico
- **South America**: Brazil, Argentina, Chile
- **Africa**: South Africa, Nigeria, Egypt, Kenya
- **Oceania**: Australia, New Zealand

### Topics
- Politics
- Economy
- Technology
- Health
- Environment
- Science
- AI

### Timeframes
- Daily
- Weekly
- Monthly
- Yearly

## 🛠️ Tech Stack

- **Framework**: LangGraph (for agentic AI workflows)
- **LLM**: OpenAI gpt-5.1-2025-11-13
- **Frontend**: Streamlit
- **Search API**: Tavily
- **Language**: Python 3.8+
- **Configuration**: INI files for easy customization

## 📦 Installation

1. **Clone the repository**
```bash
git clone https://github.com/Shikhar1121/AI-News-Summarizer.git
cd ai-news-Summarizer
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**

Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

4. **Configure settings (optional)**

Edit `src/langgraphagenticai/ui/uiconfigfile.ini` to customize:
- OpenAI model selection
- Available continents and countries
- News topics
- Timeframe options

## 🚀 Usage

1. **Run the application**
```bash
streamlit run app.py
```

2. **Select your preferences**
   - Choose a continent from the sidebar
   - Select a country (auto-populated based on continent)
   - Pick a news topic
   - Choose a timeframe (Daily/Weekly/Monthly/Yearly)

3. **Fetch news**
   - Click "🔍 Fetch Latest News"
   - Wait for the AI to fetch and summarize articles
   - View the formatted summary on the main screen

4. **Access saved summaries**
   - All summaries are automatically saved in the `AINews/` folder
   - File naming: `{Country}_{Topic}_{Timeframe}_summary.md`

## 📁 Project Structure
```
ai-news-explorer/
├── src/
│   └── langgraphagenticai/
│       ├── LLMS/
│       │   └── openaillm.py          # OpenAI LLM configuration
│       ├── graph/
│       │   └── graph_builder.py      # LangGraph workflow builder
│       ├── nodes/
│       │   └── ai_news_node.py       # News fetching, summarization, and saving logic
│       ├── state/                    
│       │   └── state.py              # State management for graph
│       ├── main.py
│       │                 
│       └── ui/
│           ├── uiconfigfile.ini      # UI configuration
│           ├── uiconfigfile.py       # Config parser
│           └── streamlitui/
│               ├── loadui.py         # Streamlit UI loader
│               └── display_result.py # Result display handler
├── AINews/                            # Auto-generated news summaries
├── app.py                            # Application entry point
├── .env                               # Environment variables (not in repo)
├── requirements.txt                   # Python dependencies
└── README.md
```

## 🔧 Configuration

### Adding New Countries
Edit `uiconfigfile.ini`:
```ini
[CONTINENTS]
Asia = India, China, Japan, Singapore, South Korea, Pakistan, Bangladesh
```

### Changing the AI Model
Edit `uiconfigfile.ini`:
```ini
[DEFAULT]
OPENAI_MODEL = gpt-5.1-2025-11-13
```

### Adding New Topics
Edit `uiconfigfile.ini`:
```ini
[TOPICS]
OPTIONS = Politics, Economy, Technology, Health, Environment, Science, AI, Sports, Entertainment
```

## 🔑 API Keys

You'll need API keys from:
- **OpenAI**: [Get API Key](https://platform.openai.com/api-keys)
- **Tavily**: [Get API Key](https://app.tavily.com/home)

## 📊 How It Works

1. **User Input**: User selects filters (continent, country, topic, timeframe)
2. **Fetch News**: Tavily API searches for relevant news articles
3. **Summarize**: OpenAI GPT processes and summarizes articles in markdown format
4. **Save**: Summary is saved locally in the `AINews/` folder
5. **Display**: Formatted summary is shown in the Streamlit UI

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request



## 🙏 Acknowledgments

- [LangGraph](https://github.com/langchain-ai/langgraph) for the agentic AI framework
- [OpenAI](https://openai.com/) for the language models
- [Tavily](https://tavily.com/) for the news search API
- [Streamlit](https://streamlit.io/) for the web framework

## 📧 Contact

Your Name - Shikhar Srivastava

Project Link: [https://github.com/Shikhar1121/AI-News-Summarizer.git](https://github.com/Shikhar1121/AI-News-Summarizer.git)

---

**Note**: This project is for educational and personal use. Please ensure you comply with API usage terms and news source licensing.
```

