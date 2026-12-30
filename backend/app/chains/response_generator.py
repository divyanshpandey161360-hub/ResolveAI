
from langchain_core.output_parsers import StrOutputParser

from app.config.llm import llm
from app.prompts.response_prompts import response_generation_prompt
from app.rag.retriever import retrieve_relevant_chunks


output_parser = StrOutputParser()


response_generation_chain = (
    response_generation_prompt
    | llm
    | output_parser
)


def generate_customer_response(
    query: str,
    k: int = 3,
    category: str | None = None
):

    # Retrieve category-relevant documents
    retrieved_documents = retrieve_relevant_chunks(
        query=query,
        k=k,
        category=category
    )

    # Prepare context
    context_parts = []

    for document in retrieved_documents:

        source = document.metadata.get(
            "source", "Unknown"
        )

        context_parts.append(
            f"Source: {source}\n"
            f"Content: {document.page_content}"
        )

    # Handle cases where no relevant information is found
    if context_parts:

        context = "\n\n".join(context_parts)

    else:

        context = """
        NO RELEVANT COMPANY DOCUMENTS WERE RETRIEVED.

        The knowledge base does not contain sufficiently
        relevant information to answer this complaint.

        Inform the customer that the support team
        needs to investigate further.
        """


    # Generate grounded customer response
    answer = response_generation_chain.invoke({

        "question": query,

        "context": context

    })


    # Return response and supporting sources
    return {

        "answer": answer,

        "sources": list({

            document.metadata.get("source", "Unknown")

            for document in retrieved_documents

        })

    }
