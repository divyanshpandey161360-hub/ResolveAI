
from app.agents.state import ResolveAIState

from langgraph.types import interrupt

from app.database.ticket_repository import update_ticket


def human_review_node(state: ResolveAIState):

    # Step 1: Prepare information for the reviewer
    classification = state["classification"]

    review_request = {

        "message": "This ticket requires human review.",

        "ticket": state["ticket"],

        "classification": classification,

        "escalation_reason": (
            classification.get("escalation_reason")
            if classification
            else None
        ),

        "question": "Do you accept this escalation?"

    }


    # Step 2: Pause and wait for the human decision
    decision = interrupt(review_request)


    # Step 3: Validate the received decision
    if not isinstance(decision, dict):
        raise ValueError("Human review must return a dictionary")

    review_decision = decision.get("decision")

    if review_decision not in ["accepted", "dismissed"]:
        raise ValueError(
            "Decision must be 'accepted' or 'dismissed'"
        )

    review_note = decision.get("note", "")

    if not isinstance(review_note, str):
        raise ValueError("Review note must be a string")


    # Step 4: Determine the new ticket status
    if review_decision == "accepted":
        status = "escalation_accepted"
    else:
        status = "escalation_dismissed"


    # Step 5: Prepare the database updates
    updates = {

        "human_review_decision": review_decision,

        "human_review_note": review_note,

        "status": status

    }


    # Step 6: Update the existing MongoDB ticket
    updated = update_ticket(
        state["ticket_id"],
        updates
    )

    if not updated:
        raise ValueError(
            f"Ticket {state['ticket_id']} was not found in MongoDB"
        )


    # Step 7: Return updates to LangGraph
    return updates
