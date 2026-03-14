# MediSync AI: Healthcare Intelligence Assistant 🩺

**MediSync AI** is a professional-grade healthcare chatbot designed to interpret complex medical documents and provide real-time clinical context. Built for the NeoStats AI Case Study, it demonstrates a modular, security-first approach to Retrieval-Augmented Generation (RAG).

---

## 🚀 Live Demo
**[🔗 Click here to view the Live App](https://medisync-ai-alina.streamlit.app/)**

---

## ✨ Key Features
* **Context-Aware RAG**: Upload medical PDFs (lab reports, prescriptions) for instant, grounded explanations.
* **Live Clinical Search**: Integrated with **Tavily API** to fetch the most recent (2026) medical data and news when local documents lack context.
* **Dual Response Modes**:
    * **Concise**: Short, high-level summaries for quick takeaways.
    * **Detailed**: Deep clinical dives with structured headers and professional explanations.
* **Security-First Design**: Implemented hybrid secret management to ensure API credentials remain protected in production.

---

## 🛠️ Technical Architecture
The project follows a modular directory structure to ensure scalability and ease of maintenance:

* `app.py`: The main entry point for the Streamlit UI.
* `config/`: Centralized configuration and secure secret management.
* `models/`: Logic for LLM initialization (Groq Llama 3.3 & Gemini 1.5).
* `utils/`: Core processing units for PDF parsing, RAG logic, and Web Search.

**Tech Stack:** LangChain, Streamlit, FAISS Vector DB, Groq, Google Generative AI, Tavily Search.

---

## 🔧 Installation & Setup
1.  **Clone the repo:**
    ```bash
    git clone [https://github.com/alinaaaaaa-2003/neostats-ai-challenge.git](https://github.com/alinaaaaaa-2003/neostats-ai-challenge.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Setup Environment Variables:**
    Create a `.env` file in the root directory and add:
    ```text
    GROQ_API_KEY=your_key
    TAVILY_API_KEY=your_key
    GOOGLE_API_KEY=your_key
    ```
4.  **Run the app:**
    ```bash
    python -m streamlit run app.py
    ```

---

## 🧠 Challenges Overcome
* **API Lifecycle Management**: Successfully migrated from deprecated models to Llama-3.3-70B for superior clinical reasoning.
* **Secret Protection**: Resolved GitHub Push Protection violations by implementing a secure, non-hardcoded credential system.
* **Cross-Environment Sync**: Managed Pathing issues on Windows to ensure 100% compatibility with Streamlit Cloud (Linux).
