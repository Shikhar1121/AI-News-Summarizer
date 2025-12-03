from configparser import ConfigParser


class Config:
    def __init__(self, config_file="./src/langgraphagenticai/ui/uiconfigfile.ini"):
        self.config = ConfigParser()
        self.config.read(config_file)

    def get_page_title(self):
        return self.config["DEFAULT"].get("PAGE_TITLE")
    
    def get_openai_model(self):
        return self.config["DEFAULT"].get("OPEN_AI_MODEL")
    
    def get_timeframe_options(self):
        return self.config["DEFAULT"].get("TIMEFRAME_OPTIONS").split(", ")
    
    def get_continents(self):
        """Returns list of continents"""
        return list(self.config["CONTINENTS"].keys())
    
    def get_countries_by_continent(self, continent):
        """Returns list of countries for a given continent"""
        return self.config["CONTINENTS"].get(continent, "").split(", ")
    
    def get_topics(self):
        """Returns list of news topics"""
        return self.config["TOPICS"].get("OPTIONS").split(", ")