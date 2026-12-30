
from datetime import datetime, timezone
from uuid import uuid4

from app.database.mongo import tickets_collection


def create_ticket(state):

    # Step 1: Generate a unique ticket ID
    ticket_id = str(uuid4())

    # Step 2: Prepare the ticket information
    ticket_document = {

        "ticket_id": ticket_id,

        "ticket": state["ticket"],

        "classification": state.get("classification"),

        "escalation_required": state.get(
            "escalation_required", False
        ),

        "response": state.get("response"),

        "sources": state.get("sources", []),

        "status": state.get("status", "received"),

        "human_review_decision": state.get(
            "human_review_decision"
        ),

        "human_review_note": state.get(
            "human_review_note"
        ),

        "created_at": datetime.now(timezone.utc),

        "updated_at": datetime.now(timezone.utc)

    }

    # Step 3: Insert the document into MongoDB
    tickets_collection.insert_one(ticket_document)

    # Step 4: Return the generated ticket ID
    return ticket_id

def get_ticket_by_id(ticket_id: str):

    # Find one ticket using its unique ticket ID
    ticket = tickets_collection.find_one({
        "ticket_id": ticket_id
    })

    if ticket is None:
        return None

    # Convert MongoDB's ObjectId into a string
    ticket["_id"] = str(ticket["_id"])

    return ticket


def get_all_tickets():

    # Retrieve all tickets, newest first
    tickets = list(
        tickets_collection.find().sort("created_at", -1)
    )

    # Convert ObjectId into strings
    for ticket in tickets:
        ticket["_id"] = str(ticket["_id"])

    return tickets

def update_ticket(ticket_id: str, updates: dict):

    # Fields that our application is allowed to update
    allowed_fields = {
        "status",
        "response",
        "sources",
        "human_review_decision",
        "human_review_note",
        "escalation_required",
        "classification"
    }

    # Check whether the requested fields are permitted
    invalid_fields = set(updates.keys()) - allowed_fields

    if invalid_fields:
        raise ValueError(
            f"Invalid fields: {invalid_fields}"
        )

    # Update the modification timestamp
    updates["updated_at"] = datetime.now(timezone.utc)

    # Find the ticket and update the specified fields
    result = tickets_collection.update_one(

        {"ticket_id": ticket_id},

        {"$set": updates}

    )

    # Check whether the ticket exists
    return result.matched_count > 0

def delete_ticket(ticket_id: str):

    # Find and delete the ticket with the given ID
    result = tickets_collection.delete_one({
        "ticket_id": ticket_id
    })

    # Check whether a document was actually deleted
    return result.deleted_count > 0
