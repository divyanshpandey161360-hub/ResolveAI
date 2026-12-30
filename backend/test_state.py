
from app.agents.state import ResolveAIState


# Initial state when a customer submits a ticket
initial_state: ResolveAIState = {

    "ticket": "My payment was deducted but my order was not placed.",

    "classification": None,

    "escalation_required": False,

    "response": None,

    "sources": [],

    "status": "received"
}


# Display the complete state
print("===== INITIAL RESOLVEAI STATE =====")

print(initial_state)


# Access individual fields
print("\nCUSTOMER TICKET:")
print(initial_state["ticket"])

print("\nCURRENT STATUS:")
print(initial_state["status"])
