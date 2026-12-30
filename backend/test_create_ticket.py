
from app.database.ticket_repository import create_ticket


# Sample ticket information
sample_state = {

    "ticket": "My payment was deducted but my order was not placed.",

    "classification": {
        "category": "payment",
        "priority": "high",
        "sentiment": "frustrated",
        "issue_summary": "Payment deducted but order not placed",
        "requires_escalation": True,
        "escalation_reason": "Payment issue requires human review"
    },

    "escalation_required": True,

    "response": None,

    "sources": [],

    "status": "awaiting_human_review",

    "human_review_decision": None,

    "human_review_note": None

}


# Insert the ticket into MongoDB
ticket_id = create_ticket(sample_state)


# Display the result
print("Ticket created successfully!")

print("Ticket ID:", ticket_id)
