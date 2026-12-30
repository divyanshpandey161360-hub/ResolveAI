
from app.database.ticket_repository import (
    create_ticket,
    get_ticket_by_id
)

from app.agents.workflow import resolveai_graph


# STEP 1: Customer complaint
ticket = """
I received OTP messages that I did not request.

I suspect someone is trying to access my account.
I cannot log in anymore.

Please help me immediately.
"""


# STEP 2: Create the initial State
initial_state = {

    "ticket": ticket,

    "classification": None,

    "escalation_required": False,

    "response": None,

    "sources": [],

    "status": "received",

    "human_review_decision": None,

    "human_review_note": None

}


# STEP 3: Create the ticket in MongoDB
ticket_id = create_ticket(initial_state)

print("\n===== TICKET CREATED =====")
print("Ticket ID:", ticket_id)


# STEP 4: Add the ticket ID to LangGraph State
initial_state["ticket_id"] = ticket_id


# STEP 5: Use the same ID for LangGraph checkpointing
config = {
    "configurable": {
        "thread_id": ticket_id
    }
}


# STEP 6: Execute LangGraph
print("\n===== EXECUTING LANGGRAPH =====")

paused_state = resolveai_graph.invoke(
    initial_state,
    config=config
)


# STEP 7: Display classification
print("\n===== CLASSIFICATION =====")

print(paused_state["classification"])

print("Escalation:", paused_state["escalation_required"])

print("Status:", paused_state["status"])


# STEP 8: Check whether the graph paused
interrupts = paused_state.get("__interrupt__", [])

if interrupts:

    print("\n===== HUMAN REVIEW REQUIRED =====")

    for item in interrupts:
        print(item.value)

else:

    print("\nGraph did not pause for human review.")
    raise RuntimeError(
        "Expected an escalation. Inspect the classification result."
    )


# STEP 9: Verify the MongoDB record
saved_ticket = get_ticket_by_id(ticket_id)

print("\n===== MONGODB RECORD =====")

print("Ticket ID:", saved_ticket["ticket_id"])

print("Category:", saved_ticket["classification"]["category"])

print("Priority:", saved_ticket["classification"]["priority"])

print("Status:", saved_ticket["status"])

print("Response:", saved_ticket["response"])


print("\nCheckpoint saved successfully.")
print("Run the separate resume script to approve this ticket.")
