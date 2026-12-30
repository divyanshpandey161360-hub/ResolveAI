
from app.agents.state import ResolveAIState

from app.chains.response_generator import generate_customer_response

from app.database.ticket_repository import update_ticket


def response_node(state: ResolveAIState):

    # Step 1: Extract ticket information
    ticket = state["ticket"]

    ticket_id = state["ticket_id"]


    # Step 2: Run our existing RAG pipeline
    classification = state.get("classification") or {}

    result = generate_customer_response(
        query=ticket,
        k=3,
        category=classification.get("category")
    )


    # Step 3: Prepare the MongoDB updates
    updates = {

        "response": result["answer"],

        "sources": result["sources"],

        "status": "response_generated"

    }


    # Step 4: Update the existing MongoDB ticket
    updated = update_ticket(ticket_id, updates)

    if not updated:
        raise ValueError(
            f"Ticket {ticket_id} was not found in MongoDB"
        )


    # Step 5: Return updates to LangGraph State
    return updates
