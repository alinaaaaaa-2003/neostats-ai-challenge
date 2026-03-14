import os
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from config.config import Config

def get_chatgroq_model(model_name="llama-3.3-70b-versatile"):
    """Initialize the Groq model for fast, high-performance inference"""
    try:
        return ChatGroq(
            api_key=Config.GROQ_API_KEY,
            model=model_name,
            temperature=0.1 # Low temperature for healthcare accuracy
        )
    except Exception as e:
        # Wrap functional code in try/except blocks to catch and log errors [cite: 53]
        raise RuntimeError(f"Error initializing Groq: {str(e)}")

def get_gemini_model(model_name="gemini-1.5-flash"):
    """Initialize the Google Gemini model for multimodal or complex healthcare reasoning"""
    try:
        return ChatGoogleGenerativeAI(
            api_key=Config.GOOGLE_API_KEY,
            model=model_name,
            temperature=0.1
        )
    except Exception as e:
        raise RuntimeError(f"Error initializing Gemini: {str(e)}")