import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()  # Load .env so API key becomes available

class WebSearchTool:
    """
    A simple wrapper around the Tavily API for web search.
    """

    def __init__(self, api_key: str | None = None):
        # If user does not pass a key, use env variable
        self.api_key = api_key or os.getenv("TAVILY_API_KEY")

        if not self.api_key:
            raise ValueError("Missing TAVILY_API_KEY. Add it in .env")

        self.client = TavilyClient(api_key=self.api_key)

    def search(self, query: str, max_results: int = 5):
        """
        Executes a web search using Tavily.
        Returns clean text results.
        """
        try:
            response = self.client.search(
                query=query,
                max_results=max_results
            )

            # Tavily returns JSON → convert to readable answer
            results = response.get("results", [])
            summary = response.get("answer", "")

            formatted = f"🔎 **Search Results**\n\nSummary:\n{summary}\n\n"

            for i, r in enumerate(results, start=1):
                formatted += f"{i}. {r.get('title')}\n{r.get('url')}\n"
                formatted += f"{r.get('content')}\n\n"

            return formatted.strip()

        except Exception as e:
            return f"Error during web search: {e}"

    def run(self, query: str) -> str:
        """
        Alias for search() method to match other tools' interface.
        """
        return self.search(query)
