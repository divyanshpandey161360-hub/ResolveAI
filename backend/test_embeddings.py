
from app.rag.embedding_model import embeddings


# Sample company policy
document_text = """
If tracking information has not changed
for more than 48 hours, the customer
should contact support.
"""


# Convert document text into an embedding
document_vector = embeddings.embed_documents(
    [document_text]
)[0]


# Sample customer question
customer_query = "My order tracking has not updated."


# Convert the customer question into an embedding
query_vector = embeddings.embed_query(
    customer_query
)


# Display results
print("Document embedding generated!")
print("Query embedding generated!")

print("\nDocument vector type:", type(document_vector))
print("Document vector dimensions:", len(document_vector))

print("\nQuery vector type:", type(query_vector))
print("Query vector dimensions:", len(query_vector))

print("\nFirst 10 document vector values:")
print(document_vector[:10])

print("\nFirst 10 query vector values:")
print(query_vector[:10])
