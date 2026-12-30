
import uuid

from langgraph.types import Command

from app.agents.workflow import resolveai_graph


# STEP 1: Create the initial State
initial_state = {

    "ticket": """
    I received OTP messages that I did not request.

    I believe someone is trying to access my account.
    I cannot access my account anymore.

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


# STEP 2: Create a unique thread ID
thread_id = str(uuid.uuid4())

config = {
    "configurable": {
        "thread_id": thread_id
    }
}


# STEP 3: Execute the graph
print("\n===== STARTING RESOLVEAI =====")

paused_state = resolveai_graph.invoke(
    initial_state,
    config=config
)


# STEP 4: Display the interruption
print("\n===== HUMAN REVIEW REQUIRED =====")

print("Status:", paused_state["status"])

interrupts = paused_state.get("__interrupt__", [])

for item in interrupts:
    print("Review Request:")
    print(item.value)


# STEP 5: Simulate a human reviewer's decision
human_decision = {

    "decision": "accepted",

    "note": "Suspected account compromise. Forward to security support."

}


# STEP 6: Resume the graph
print("\n===== RESUMING WORKFLOW =====")

final_state = resolveai_graph.invoke(

    Command(resume=human_decision),

    config=config

)


# STEP 7: Display the final State
print("\n===== FINAL RESOLVEAI STATE =====")

print("Human Decision:", final_state["human_review_decision"])

print("Reviewer Note:", final_state["human_review_note"])

print("Final Status:", final_state["status"])
