
from app.agents.state import ResolveAIState

from app.chains.ticket_classifier import classify_ticket

from app.database.ticket_repository import update_ticket


def classification_node(state: ResolveAIState):

    # Step 1: Extract the ticket information
    ticket = state["ticket"]

    ticket_id = state["ticket_id"]


    # Step 2: Execute our existing classification chain
    classification_result = classify_ticket(ticket)


    # Step 3: Convert Pydantic output into a dictionary
    classification_data = classification_result.model_dump()


    # Step 4: Extract the escalation requirement
    escalation_required = classification_data["requires_escalation"]


    # Step 5: Determine the current status
    status = (
        "awaiting_human_review"
        if escalation_required
        else "classified"
    )


    # Step 6: Prepare the MongoDB updates
    updates = {

        "classification": classification_data,

        "escalation_required": escalation_required,

        "status": status

    }


    # Step 7: Update the existing MongoDB ticket
    updated = update_ticket(ticket_id, updates)

    if not updated:
        raise ValueError(
            f"Ticket {ticket_id} was not found in MongoDB"
        )


    # Step 8: Return updates to LangGraph State
    return updates
