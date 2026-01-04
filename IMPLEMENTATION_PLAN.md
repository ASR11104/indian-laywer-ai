# Implementation Plan: Indian Lawyer AI

## 1. Project Setup & Configuration
- [x] **Initialize Project**: Create project structure.
- [x] **Define Tech Stack**: Python, LlamaIndex, ChromaDB, Ollama (Local), Streamlit.
- [x] **Dependencies**: Create `requirements.txt` with local LLM support.
- [x] **Environment**: Create virtual environment and install dependencies.
- [x] **Secrets**: Setup `.env` (Optional for local setup).

## 2. Data Ingestion Pipeline
- [x] **Data Directory**: Create `data/` folder for storing legal PDFs/Text files.
- [x] **Ingestion Script**: Create `ingest.py` to:
    - [x] Load documents from `data/`.
    - [x] Split text into chunks.
    - [x] Generate embeddings using **HuggingFace** (Local).
    - [x] Store embeddings in **ChromaDB**.

## 3. RAG Engine (Retrieval-Augmented Generation)
- [x] **Query Engine**: Create `engine.py` to:
    - [x] Initialize the LLM (**Ollama Llama 3**).
    - [x] Load the ChromaDB index.
    - [x] Configure the retriever (top-k matches).
    - [x] Define the system prompt (persona: Expert Indian Lawyer).

## 4. User Interface (Streamlit)
- [x] **Basic Scaffold**: `app.py` created.
- [x] **Integration**: Connect `app.py` to `engine.py`.
- [x] **Chat Experience**:
    - [x] Streaming responses.
    - [x] Displaying "Sources" (which legal doc was referenced).
    - [x] Chat History.

## 5. Testing & Validation
- [x] **Initial Test**: Verified with sample legal document (`sample_law.txt`).
- [ ] **Comprehensive Data**: Ingest real Indian legal codes (IPC, CrPC).
- [ ] **Accuracy Tuning**: Adjust chunk sizes and retrieval parameters if needed.

## 6. Future Enhancements
- [ ] **Citation**: Exact article/section referencing.
- [ ] **Multi-modal**: Support scanning images of legal notices.
- [ ] **Voice Interface**: Speak queries and hear answers.
