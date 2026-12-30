from app.rag.vector_store import get_vector_store

vector_store = get_vector_store()

query = """
My order was supposed to arrive three days ago,
but my tracking status has not changed.
What should I do?
"""

results = vector_store.similarity_search_with_relevance_scores(
    query=query,
    k=9
)

for i, (document, score) in enumerate(results):

    print(f"\nCHUNK {i + 1}")
    print("RELEVANCE SCORE:", round(score, 4))
    print("SOURCE:", document.metadata["source"])
    print("CONTENT:", document.page_content)