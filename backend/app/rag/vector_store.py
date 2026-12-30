
from pathlib import Path
from langchain_chroma import Chroma

from app.rag.embedding_model import embeddings

# Locate the backend directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Folder where ChromaDB will save its data
CHROMA_DIR = BASE_DIR / "chroma_db"

# Name of our ChromaDB collection
COLLECTION_NAME = "northstar_support"

def create_vector_store(chunks):

    # Create a ChromaDB connection
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    # Create unique IDs for our chunks
    chunk_ids = [
        f"{chunk.metadata['source']}:{chunk.metadata['start_index']}"
        for chunk in chunks
    ]

    # Add chunks to ChromaDB
    vector_store.add_documents(
        documents=chunks,
        ids=chunk_ids
    )
    return vector_store

def get_vector_store():

    # Reconnect to the existing ChromaDB collection
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )
    return vector_store
