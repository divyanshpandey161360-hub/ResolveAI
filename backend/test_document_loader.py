
from app.rag.document_loader import load_policy_documents


# Load all company policy documents
documents = load_policy_documents()


# Print the total number of documents
print("Total documents loaded:", len(documents))


# Display each document
for document in documents:

    print("\n-----------------------------")

    print("Source:", document.metadata["source"])

    print("Content:")
    print(document.page_content)
