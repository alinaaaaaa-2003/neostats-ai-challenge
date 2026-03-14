import streamlit as st
import os
from config.config import Config, validate_config
from models.llm import get_chatgroq_model, get_gemini_model
from utils.rag_logic import process_medical_pdf, get_healthcare_context
from utils.search_logic import get_web_search_tool, perform_medical_search

def main():
    # Set page configuration as per modular design principles
    st.set_page_config(page_title=Config.APP_NAME, page_icon="⚕️", layout="wide")
    
    # Validate API keys on startup [cite: 53]
    validate_config()

    # --- Sidebar: Task 3 - Response Modes & Task 1 - RAG Setup ---
    with st.sidebar:
        st.title("Settings & Tools")
        
        # UI for Task 3: Response Modes [cite: 24, 25]
        response_mode = st.radio(
            "Select Response Mode:",
            ["Concise", "Detailed"],
            help="Concise: Short summaries. Detailed: In-depth clinical explanations." 
        )
        
        st.divider()
        
        # UI for Task 1: RAG Integration (Local Documents) [cite: 16, 17]
        st.subheader("📁 Medical Documents")
        uploaded_file = st.file_uploader("Upload Healthcare PDF", type="pdf")
        
        if st.button("Clear Chat History"):
            st.session_state.messages = []
            st.rerun()

    st.title(f"⚕️ {Config.APP_NAME}")
    st.markdown("*Intelligent, contextual healthcare analysis powered by RAG and Live Search.*")

    # Initialize Session States
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "retriever" not in st.session_state:
        st.session_state.retriever = None

    
    if uploaded_file and st.session_state.retriever is None:
        with st.spinner("Analyzing medical document using RAG..."):
            temp_path = f"temp_{uploaded_file.name}"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            
            st.session_state.retriever = process_medical_pdf(temp_path)
            os.remove(temp_path) 
            st.success("Document analyzed successfully!")

    
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

   
    if prompt := st.chat_input("Ask a medical question..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            try:
                
                llm = get_chatgroq_model()
                
                
                context = ""
                if st.session_state.retriever:
                    context = get_healthcare_context(st.session_state.retriever, prompt)
                
                
                if not context:
                    search_tool = get_web_search_tool()
                    if search_tool:
                        with st.spinner("Performing real-time web search..."):
                            context = perform_medical_search(prompt, search_tool)

                
                mode_instruction = "Be concise and summarize." if response_mode == "Concise" else "Provide a detailed, in-depth clinical explanation."
                final_prompt = f"""
                You are a professional Healthcare Assistant.
                {mode_instruction}
                Use the following context to answer: {context}
                
                Patient Query: {prompt}
                """
                
                response = llm.invoke(final_prompt).content
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})

            except Exception as e:
                st.error(f"Error: {str(e)}") 

if __name__ == "__main__":
    main()