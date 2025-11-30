from tools.heart_tool import HeartDiseaseDBTool
from tools.cancer_tool import CancerDBTool
from tools.diabetes_tool import DiabetesDBTool
from tools.web_search_tool import WebSearchTool

class MedicalToolRouter: # Routes medical questions to appropriate tools
    def __init__(self, serpapi_key=None): # Initialize all tools
        self.heart_tool = HeartDiseaseDBTool() # Tool to query the heart disease database
        self.cancer_tool = CancerDBTool() # Tool to query the cancer database
        self.diabetes_tool = DiabetesDBTool() # Tool to query the diabetes database
        self.web_search_tool = WebSearchTool(api_key=serpapi_key) # Tool for general medical web search

    def route(self, question: str) -> str: # Route question to appropriate tool
        # Lowercase for simple keyword matching
        q = question.lower()

        # Basic keywords for DB tools
        heart_keywords = ["heart", "cardiac", "cholesterol", "blood pressure"] 
        cancer_keywords = ["cancer", "tumor", "carcinoma", "malignant", "benign"]
        diabetes_keywords = ["diabetes", "glucose", "insulin", "blood sugar"]

        # If question contains heart keywords, send to heart DB
        if any(kw in q for kw in heart_keywords):
            return self.heart_tool.run(question)

        # Cancer keywords
        elif any(kw in q for kw in cancer_keywords):
            return self.cancer_tool.run(question)

        # Diabetes keywords
        elif any(kw in q for kw in diabetes_keywords):
            return self.diabetes_tool.run(question)

        # Otherwise fallback to web search for general medical knowledge
        else:
            return self.web_search_tool.run(question)
