
from app.agents.state import ResolveAIState

from app.agents.response_node import response_node


# Step 1: Create an initial State
initial_state: ResolveAIState = {

    "ticket": """
    My order was supposed to arrive three days ago,
    but my tracking status has not changed.
    What should I do?
    """,

    "classification": None,

    "escalation_required": False,

    "response": None,

    "sources": [],

    "status": "received"
}


# Step 2: Execute the RAG response node
node_updates = response_node(initial_state)


# Step 3: Merge the returned updates into State
updated_state = {
    **initial_state,
    **node_updates
}


# Step 4: Display the updated State
print("\n===== GENERATED RESPONSE =====")

print(updated_state["response"])


print("\n===== RETRIEVED SOURCES =====")

for source in updated_state["sources"]:
    print(source)


print("\n===== CURRENT STATUS =====")

print(updated_state["status"])
