
from langgraph.types import Command

from app.agents.workflow import resolveai_graph

from app.database.ticket_repository import get_ticket_by_id


# Replace this with the Ticket ID printed by the first script
ticket_id = "c998158b-ef7b-457c-a643-0d8bdb26cec3"


# Use the SAME ticket ID as the LangGraph thread ID
config = {
    "configurable": {
        "thread_id": ticket_id
    }
}


# Simulate a human reviewer's decision
human_decision = {

    "decision": "accepted",

    "note": (
        "Suspected account compromise. "
        "Forwarded to security support."
    )

}


# STEP 1: Resume the interrupted workflow
print("\n===== RESUMING WORKFLOW =====")

final_state = resolveai_graph.invoke(

    Command(resume=human_decision),

    config=config

)


# STEP 2: Retrieve the updated ticket from MongoDB
saved_ticket = get_ticket_by_id(ticket_id)


# STEP 3: Display the updated information
print("\n===== FINAL LANGGRAPH STATE =====")

print("Decision:", final_state["human_review_decision"])

print("Note:", final_state["human_review_note"])

print("Status:", final_state["status"])


print("\n===== UPDATED MONGODB RECORD =====")

print("Ticket ID:", saved_ticket["ticket_id"])

print("Decision:", saved_ticket["human_review_decision"])

print("Reviewer Note:", saved_ticket["human_review_note"])

print("Final Status:", saved_ticket["status"])
