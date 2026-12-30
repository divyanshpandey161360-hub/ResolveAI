
from app.rag.vector_store import get_vector_store


# Map ticket categories to their relevant knowledge-base files
CATEGORY_SOURCE_MAP = {

    "delivery": "delivery_policy.txt",

    "refund": "refund_policy.txt",

    "account_access": "account_security.txt"

}


def retrieve_relevant_chunks(
    query: str,
    k: int = 3,
    category: str | None = None
):

    # Connect to the existing vector database
    vector_store = get_vector_store()

    # Retrieve only category-specific documents when mapping exists
    source = CATEGORY_SOURCE_MAP.get(category)

    search_kwargs = {
        "k": k
    }

    if source:
        search_kwargs["filter"] = {
            "source": source
        }

    # Retrieve documents with relevance scores
    results = vector_store.similarity_search_with_relevance_scores(
        query=query,
        **search_kwargs
    )

    # Remove documents with weak relevance
    MIN_RELEVANCE_SCORE = 0.25

    relevant_documents = [

        document

        for document, score in results

        if score >= MIN_RELEVANCE_SCORE

    ]

    return relevant_documents
