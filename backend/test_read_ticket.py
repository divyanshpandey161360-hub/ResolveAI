
from app.database.ticket_repository import (
    get_ticket_by_id,
    get_all_tickets
)


# STEP 1: Retrieve all tickets
tickets = get_all_tickets()

print("\n===== ALL CUSTOMER TICKETS =====")

print("Total tickets:", len(tickets))


# STEP 2: Display basic information
for ticket in tickets:

    print("\nTicket ID:", ticket["ticket_id"])

    print("Category:", ticket["classification"]["category"])

    print("Priority:", ticket["classification"]["priority"])

    print("Status:", ticket["status"])


# STEP 3: Retrieve one particular ticket
if tickets:

    selected_id = tickets[0]["ticket_id"]

    ticket = get_ticket_by_id(selected_id)

    print("\n===== INDIVIDUAL TICKET =====")

    print("Ticket ID:", ticket["ticket_id"])

    print("Customer Complaint:", ticket["ticket"])

    print("Classification:", ticket["classification"])

    print("Escalation Required:", ticket["escalation_required"])

    print("Status:", ticket["status"])

else:

    print("No tickets found.")
