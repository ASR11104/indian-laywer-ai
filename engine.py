import os
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
import chromadb
from llama_index.core import Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from dotenv import load_dotenv

load_dotenv()

# Configuration
PERSIST_DIR = "./chroma_db"
COLLECTION_NAME = "indian_legal_docs"

def get_chat_engine():
    # 1. Setup LLM & Embedding Model (Local)
    # Ensure you have 'llama3' pulled in Ollama: `ollama pull llama3`
    Settings.llm = Ollama(model="llama3", request_timeout=300.0)
    Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

    # 2. Connect to ChromaDB
    db = chromadb.PersistentClient(path=PERSIST_DIR)
    chroma_collection = db.get_or_create_collection(COLLECTION_NAME)
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    
    # 3. Load Index
    # We assume the index was already created by ingest.py
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    index = VectorStoreIndex.from_vector_store(
        vector_store, storage_context=storage_context
    )

    # 4. Create Chat Engine
    # "context" mode retrieves relevant context from the index and injects it into the prompt
    system_prompt = (
        "You are an expert Indian Lawyer AI assistant. "
        "Your goal is to answer legal questions accurately based ONLY on the provided context. "
        "If the answer is not in the context, say 'I cannot find relevant legal documents for this query.' "
        "Cite the specific document or section if possible. "
        "Be professional, precise, and helpful."
    )
    
    chat_engine = index.as_chat_engine(
        chat_mode="context",
        system_prompt=system_prompt,
        similarity_top_k=3  # Retrieve top 3 relevant chunks
    )

    return chat_engine
