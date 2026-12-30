
from app.agents.workflow import resolveai_graph


# Use a unique ID for this test ticket
thread_id = "resolveai-security-review-001"

config = {
    "configurable": {
        "thread_id": thread_id
    }
}


# Initial State
initial_state = {

    "ticket": """
    I received OTP messages that I did not request.

    I suspect someone is trying to access my account.
    I cannot log in anymore.

    Please help me immediately.
    """,

    "classification": None,

    "escalation_required": False,

    "response": None,

    "sources": [],

    "status": "received",

    "human_review_decision": None,

    "human_review_note": None

}


# Execute the graph
print("\n===== STARTING RESOLVEAI =====")

paused_state = resolveai_graph.invoke(
    initial_state,
    config=config
)


# Display the paused State
print("\n===== WORKFLOW PAUSED =====")

print("Thread ID:", thread_id)

print("Status:", paused_state["status"])

print("Escalation required:", paused_state["escalation_required"])


# Display the human review request
for item in paused_state.get("__interrupt__", []):

    print("\nHUMAN REVIEW REQUEST:")
    print(item.value)


print("\nCheckpoint saved in SQLite.")
print("This Python process can now exit.")
