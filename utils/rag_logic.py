import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from models.embeddings import get_embedding_model
from config.config import Config

def process_medical_pdf(file_path):
    """
    Task 1: RAG Integration. 
    Processes a PDF and creates a vector store for retrieval.
    """
    try:
        # Load the healthcare document
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        # Split document into manageable chunks for the LLM
        # Using Config values for modularity
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=Config.CHUNK_SIZE,
            chunk_overlap=Config.CHUNK_OVERLAP
        )
        chunks = text_splitter.split_documents(documents)

        # Retrieve the embedding model from models/embeddings.py
        embeddings = get_embedding_model()

        # Create a local vector database using FAISS
        vector_db = FAISS.from_documents(chunks, embeddings)
        
        # Return as a retriever object
        return vector_db.as_retriever(search_kwargs={"k": 3})

    except Exception as e:
        # Wrap functional code in try/except blocks to catch and log errors
        print(f"Error processing medical PDF: {e}")
        return None

def get_healthcare_context(retriever, query):
    """
    Retrieves relevant medical text chunks based on the user's query.
    """
    try:
        if not retriever:
            return ""
        
        # Search the vector database for relevant info
        docs = retriever.invoke(query)
        
        # Combine chunks into a single context string
        context = "\n\n".join([doc.page_content for doc in docs])
        return context
    except Exception as e:
        print(f"Error retrieving context: {e}")
        return ""