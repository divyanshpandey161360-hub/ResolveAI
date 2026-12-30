
from app.rag.document_loader import load_policy_documents
from app.rag.text_splitter import split_documents


# Step 1: Load the original documents
documents = load_policy_documents()

print("Original document count:", len(documents))


# Step 2: Split the documents
chunks = split_documents(documents)

print("Total chunks generated:", len(chunks))


# Step 3: Inspect the generated chunks
for i, chunk in enumerate(chunks):

    print("\n================================")

    print("CHUNK NUMBER:", i + 1)

    print("SOURCE:", chunk.metadata["source"])

    print("START INDEX:", chunk.metadata["start_index"])

    print("CHUNK LENGTH:", len(chunk.page_content))

    print("CONTENT:")
    print(chunk.page_content)
