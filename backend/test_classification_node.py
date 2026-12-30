
from app.agents.state import ResolveAIState

from app.agents.classification_node import classification_node


# Step 1: Create the initial State
initial_state: ResolveAIState = {

    "ticket": """
    My payment was deducted from my bank account,
    but my order was never placed.

    I have been waiting for three days.
    """,

    "classification": None,

    "escalation_required": False,

    "response": None,

    "sources": [],

    "status": "received"
}


# Step 2: Execute the classification node
node_updates = classification_node(initial_state)


# Step 3: Merge the returned updates into our State
updated_state = {
    **initial_state,
    **node_updates
}


# Step 4: Display the updated State
print("\n===== UPDATED RESOLVEAI STATE =====")

print("Original Ticket:", updated_state["ticket"])

print("\nClassification:")
print(updated_state["classification"])

print("\nCategory:")
print(updated_state["classification"]["category"])

print("\nPriority:")
print(updated_state["classification"]["priority"])

print("\nSentiment:")
print(updated_state["classification"]["sentiment"])

print("\nEscalation Required:")
print(updated_state["escalation_required"])

print("\nCurrent Status:")
print(updated_state["status"])
