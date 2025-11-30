import re
from tools.web_search_tool import WebSearchTool

class MainMedicalAgent:
    """
    Central routing agent for all medical models (cancer, diabetes, heart).
    Decides whether to:
        - Call a prediction agent
        - Use Tavily web search
        - Answer directly
    """

    def __init__(self):
        # Load web search tool
        self.web_tool = WebSearchTool()

        # Registered agents (heart, diabetes, cancer)
        self.sub_agents = {}

    def register_agent(self, name: str, agent):
        """
        Allows registering agents such as:
            - CancerPredictAgent
            - DiabetesPredictAgent
            - HeartPredictAgent
        """
        self.sub_agents[name.lower()] = agent

    def detect_predict_intent(self, question: str):
        """
        Check if the user is asking for prediction.
        Example:
            "predict heart disease"
            "can you check if I have diabetes"
        """
        patterns = [
            r"predict (.+)",
            r"check if I have (.+)",
            r"do I have (.+)",
            r"detect (.+)",
            r"diagnose (.+)",
        ]

        for p in patterns:
            match = re.search(p, question.lower())
            if match:
                return match.group(1).strip()

        return None

    def route(self, question: str) -> str:
        q = question.lower()

        # STEP 1: Detect model prediction intent
        condition = self.detect_predict_intent(q)
        if condition:
            for name, agent in self.sub_agents.items():
                if name in condition:
                    return agent.predict(question)

        # STEP 2: If question includes medical search keywords → web search
        medical_keywords = [
            "symptom", "treatment", "medicine", "cure",
            "side effects", "cause", "risk", "what is",
            "definition", "disease", "health"
        ]

        if any(word in q for word in medical_keywords):
            return self.web_tool.search(question)

        # STEP 3: Fallback response
        return (
            "I'm designed for medical prediction and web medical info.\n"
            "Example questions:\n"
            "- Predict heart disease\n"
            "- Symptoms of diabetes\n"
            "- Treatment for lung cancer"
        )
