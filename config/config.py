import os
import streamlit as st
from dotenv import load_dotenv

# 1. Load local .env file (Only works for local testing)
load_dotenv()

class Config:
    """
    Centralized configuration to manage API keys and application settings.
    Prioritizes Streamlit Secrets (Cloud) and falls back to Environment Variables (Local).
    """
    
    # 2. Hybrid Secret Management
    # Logic: If running on Streamlit Cloud, st.secrets is used. 
    # If running locally, os.getenv pulls from your .env file.
    GROQ_API_KEY = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
    TAVILY_API_KEY = st.secrets.get("TAVILY_API_KEY") or os.getenv("TAVILY_API_KEY")
    GOOGLE_API_KEY = st.secrets.get("GOOGLE_API_KEY") or os.getenv("GOOGLE_API_KEY")

    # 3. Healthcare App Specific Settings
    APP_NAME = "MediSync AI Healthcare Assistant"
    
    # 4. RAG Logic Constants
    CHUNK_SIZE = 1000   # Number of characters per text chunk
    CHUNK_OVERLAP = 200 # Overlap to maintain context between chunks
    
    # 5. Default LLM Model Selection (Updated to non-decommissioned model)
    DEFAULT_LLM_MODEL = "llama-3.3-70b-versatile"

def validate_config():
    """
    Ensures mandatory keys are present and displays a UI error if missing.
    """
    try:
        if not Config.GROQ_API_KEY:
            st.error("Missing GROQ_API_KEY! Add it to your .env or Streamlit Secrets.")
            return False
        if not Config.TAVILY_API_KEY:
            st.warning("TAVILY_API_KEY missing. Web search feature will be disabled.")
        return True
    except Exception as e:
        st.error(f"Configuration Initialization Error: {e}")
        return False