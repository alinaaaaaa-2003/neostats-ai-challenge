import os
from langchain_huggingface import HuggingFaceEmbeddings

def get_embedding_model():
    """
    Initialize the embedding model for processing healthcare documents.
    This model turns medical text into vectors for RAG.
    """
    try:
        
        model_name = "sentence-transformers/all-MiniLM-L6-v2"
        
       
        embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={'device': 'cpu'} 
        )
        return embeddings
    except Exception as e:
        
        raise RuntimeError(f"Error initializing embedding model: {str(e)}")