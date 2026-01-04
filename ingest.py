import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
import chromadb
from llama_index.core import Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from dotenv import load_dotenv

load_dotenv()

# Configuration
DATA_DIR = "./data"
PERSIST_DIR = "./chroma_db"
COLLECTION_NAME = "indian_legal_docs"

def ingest_documents():
    print(f"Loading documents from {DATA_DIR}...")
    
    # Check if data directory exists and is not empty
    if not os.path.exists(DATA_DIR) or not os.listdir(DATA_DIR):
        print(f"Warning: {DATA_DIR} is empty or does not exist. Please add PDF/Text files.")
        return

    # 1. Setup Embedding Model (Local)
    print("Initializing local embedding model...")
    Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

    # 2. Load Data
    reader = SimpleDirectoryReader(input_dir=DATA_DIR, recursive=True)
    documents = reader.load_data()
    print(f"Loaded {len(documents)} document chunks.")

    # 3. Setup ChromaDB
    print("Setting up ChromaDB...")
    db = chromadb.PersistentClient(path=PERSIST_DIR)
    chroma_collection = db.get_or_create_collection(COLLECTION_NAME)
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    # 4. Create Index (This will generate embeddings locally and store them)
    print("Generating embeddings and indexing...")
    
    index = VectorStoreIndex.from_documents(
        documents, storage_context=storage_context
    )

    print("Ingestion complete! Data stored in ChromaDB.")

if __name__ == "__main__":
    ingest_documents()
