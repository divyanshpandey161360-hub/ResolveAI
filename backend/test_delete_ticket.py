
from app.database.ticket_repository import (
    create_ticket,
    delete_ticket,
    get_ticket_by_id
)


# STEP 1: Create a temporary test ticket
test_state = {

    "ticket": "Temporary ticket created for Delete testing.",

    "classification": {
        "category": "other",
        "priority": "low",
        "sentiment": "neutral",
        "issue_summary": "Temporary test ticket",
        "requires_escalation": False,
        "escalation_reason": None
    },

    "escalation_required": False,

    "response": "This is a temporary test response.",

    "sources": [],

    "status": "resolved",

    "human_review_decision": None,

    "human_review_note": None
}


# STEP 2: Insert the temporary ticket
ticket_id = create_ticket(test_state)

print("Temporary ticket created:", ticket_id)


# STEP 3: Delete the temporary ticket
success = delete_ticket(ticket_id)

if success:

    print("\nTicket deleted successfully!")

else:

    print("\nTicket deletion failed!")


# STEP 4: Verify that the ticket no longer exists
deleted_ticket = get_ticket_by_id(ticket_id)

if deleted_ticket is None:

    print("Verification successful: Ticket no longer exists.")

else:

    print("Ticket still exists in the database.")
