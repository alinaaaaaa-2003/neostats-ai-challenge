import os
from langchain_huggingface import HuggingFaceEmbeddings

def get_embedding_model():
    """
    Initialize the embedding model for processing healthcare documents.
    This model turns medical text into vectors for RAG.
    """
    try:
        # Using a reliable, open-source model that works well for text chunks
        model_name = "sentence-transformers/all-MiniLM-L6-v2"
        
        # Initialize the embeddings
        embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={'device': 'cpu'} # Ensures compatibility on Streamlit Cloud
        )
        return embeddings
    except Exception as e:
        # Wrap functional code in try/except blocks to catch and log errors
        raise RuntimeError(f"Error initializing embedding model: {str(e)}")