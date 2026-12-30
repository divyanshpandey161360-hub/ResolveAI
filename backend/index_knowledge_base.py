
from app.rag.document_loader import load_policy_documents
from app.rag.text_splitter import split_documents
from app.rag.vector_store import create_vector_store


# Step 1: Load original policy documents
documents = load_policy_documents()

print("Original documents loaded:", len(documents))


# Step 2: Split documents into chunks
chunks = split_documents(documents)

print("Total chunks generated:", len(chunks))


# Step 3: Store chunks in ChromaDB
vector_store = create_vector_store(chunks)

print("\nKnowledge base successfully indexed!")

print("Stored chunks:", len(chunks))
print("Database location:", vector_store._collection.name)
