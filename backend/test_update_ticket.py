
from app.database.ticket_repository import (
    get_all_tickets,
    get_ticket_by_id,
    update_ticket
)


# STEP 1: Get an existing ticket
tickets = get_all_tickets()


if not tickets:

    print("No tickets available to update.")

else:

    # Select the first ticket
    selected_ticket = tickets[0]

    ticket_id = selected_ticket["ticket_id"]

    print("Updating Ticket:", ticket_id)


    # STEP 2: Prepare the new values
    updates = {

        "status": "escalation_accepted",

        "human_review_decision": "accepted",

        "human_review_note": (
            "Reviewed by support employee. "
            "Forwarded to the appropriate department."
        )

    }


    # STEP 3: Update the ticket in MongoDB
    success = update_ticket(ticket_id, updates)


    # STEP 4: Check whether the update succeeded
    if success:

        print("\nTicket updated successfully!")

        # Retrieve the updated ticket
        updated_ticket = get_ticket_by_id(ticket_id)

        print("\n===== UPDATED TICKET =====")

        print("Ticket ID:", updated_ticket["ticket_id"])

        print("Status:", updated_ticket["status"])

        print(
            "Human Decision:",
            updated_ticket["human_review_decision"]
        )

        print(
            "Reviewer Note:",
            updated_ticket["human_review_note"]
        )

    else:

        print("Ticket not found.")
