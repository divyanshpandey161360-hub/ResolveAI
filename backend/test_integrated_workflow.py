
from app.database.ticket_repository import (
    create_ticket,
    get_ticket_by_id
)

from app.agents.workflow import resolveai_graph


# STEP 1: Prepare the initial ticket information

ticket = """
My order was supposed to arrive three days ago.

My tracking status has not changed.
What should I do?
"""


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


# STEP 2: Create the ticket in MongoDB

ticket_id = create_ticket(initial_state)

print("\n===== TICKET CREATED IN MONGODB =====")

print("Ticket ID:", ticket_id)


# STEP 3: Add the generated ID to LangGraph State

initial_state["ticket_id"] = ticket_id


# STEP 4: Use the same ID as the LangGraph thread ID

config = {

    "configurable": {

        "thread_id": ticket_id

    }

}


# STEP 5: Execute the complete LangGraph workflow

print("\n===== EXECUTING LANGGRAPH =====")

final_state = resolveai_graph.invoke(
    initial_state,
    config=config
)


# STEP 6: Display the workflow result

print("\n===== LANGGRAPH RESULT =====")

print("Classification:", final_state["classification"])

print("Escalation Required:", final_state["escalation_required"])

print("Status:", final_state["status"])

print("Response:", final_state["response"])

print("Sources:", final_state["sources"])


# STEP 7: Retrieve the same ticket from MongoDB

saved_ticket = get_ticket_by_id(ticket_id)


print("\n===== MONGODB RECORD =====")

print("Ticket ID:", saved_ticket["ticket_id"])

print("Category:", saved_ticket["classification"]["category"])

print("Priority:", saved_ticket["classification"]["priority"])

print("Escalation:", saved_ticket["escalation_required"])

print("Status:", saved_ticket["status"])

print("Response:", saved_ticket["response"])

print("Sources:", saved_ticket["sources"])


# STEP 8: Check whether the graph paused

if final_state.get("__interrupt__"):

    print("\nWorkflow paused for human review.")

else:

    print("\nWorkflow completed without interruption.")
