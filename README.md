# Indian Lawyer AI

An AI-powered legal assistant that answers questions based on Indian legal documents using Retrieval-Augmented Generation (RAG).

## 🚀 Tech Stack
- **Framework**: [LlamaIndex](https://www.llamaindex.ai/) (Orchestration)
- **UI**: [Streamlit](https://streamlit.io/)
- **LLM**: [Ollama](https://ollama.com/) (Local Llama 3)
- **Embeddings**: HuggingFace (`BAAI/bge-small-en-v1.5`)
- **Vector Store**: [ChromaDB](https://www.trychroma.com/) (Persistent Local Storage)

## 🛠️ Installation & Setup

### 1. Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com/download) installed and running.

### 2. Setup Local LLM
Pull the required model in Ollama:
```bash
ollama pull llama3
```

### 3. Clone & Install Dependencies
```bash
# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### 4. Ingest Data
Place your legal text files/PDFs in the `data/` directory and run:
```bash
python ingest.py
```
*Note: A sample law file is provided in `data/sample_law.txt`.*

### 5. Run the Application
```bash
streamlit run app.py
```

## 📂 Project Structure
```
├── app.py                  # Streamlit Frontend
├── engine.py               # RAG Logic (Retrieval & Generation)
├── ingest.py               # Data Ingestion Script
├── requirements.txt        # Python Dependencies
├── data/                   # Legal Documents Directory
│   └── sample_law.txt
└── chromadb/               # Vector Database Storage (Created after ingestion)
```

## ✨ Features
- **Local Privacy**: Runs entirely locally using Ollama and local embeddings.
- **RAG Architecture**: Retrieves relevant legal context before answering.
- **Source Citations**: Shows which documents were used to generate the answer.
- **Streaming Responses**: Fast, typewriter-style output.
