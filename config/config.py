import os
from dotenv import load_dotenv

# Load variables from .env file into the system environment
load_dotenv()

class Config:
    """
    Centralized configuration to manage API keys and application settings.
    This follows the modularity requirement of the blueprint.
    """
    
    # API Keys fetched from environment variables for security 
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    
    # Optional: Google Gemini Key
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

    # Healthcare App Specific Settings
    APP_NAME = "MediSync AI Healthcare Assistant"
    
    # RAG Logic Constants
    CHUNK_SIZE = 1000  # Number of characters per text chunk
    CHUNK_OVERLAP = 200 # Overlap to maintain context between chunks
    
    # Default LLM Model Selection
    DEFAULT_LLM_MODEL = "llama-3.1-70b-versatile"

def validate_config():
    """
    Ensures mandatory keys are present to prevent the app from crashing.
    Implements the recommended try/except logic principle.
    """
    try:
        if not Config.GROQ_API_KEY:
            raise ValueError("Missing GROQ_API_KEY in .env file.")
        if not Config.TAVILY_API_KEY:
            print("Warning: TAVILY_API_KEY missing. Web search will be disabled.")
    except Exception as e:
        print(f"Configuration Error: {e}")