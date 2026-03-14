from langchain_community.tools.tavily_search import TavilySearchResults
from config.config import Config

def get_web_search_tool(max_results=3):
    """
    Initializes the Tavily search tool for real-time medical research.
    Keeps logic in utils as per project guidelines.
    """
    try:
        # Check if API key exists
        if not Config.TAVILY_API_KEY:
            return None
            
        # Initialize search tool
        # 'search_depth="advanced"' is better for medical queries
        search_tool = TavilySearchResults(
            api_key=Config.TAVILY_API_KEY,
            max_results=max_results,
            search_depth="advanced"
        )
        return search_tool
        
    except Exception as e:
        # Wrap functional code in try/except blocks to catch and log errors
        print(f"Error initializing Web Search: {str(e)}")
        return None

def perform_medical_search(query, search_tool):
    """
    Executes a search and formats the results for the LLM.
    """
    try:
        if not search_tool:
            return "Search tool not available."
            
        results = search_tool.invoke({"query": query})
        return results
    except Exception as e:
        return f"Search execution error: {str(e)}"