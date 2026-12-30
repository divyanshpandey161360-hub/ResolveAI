
from langgraph.types import Command

from app.agents.workflow import resolveai_graph


# Same thread ID used in the first script
thread_id = "resolveai-security-review-001"

config = {
    "configurable": {
        "thread_id": thread_id
    }
}


# Human reviewer's decision
human_decision = {
    "decision": "accepted",
    "note": "Suspected account compromise. Forward to security support."
}


print("\n===== RESUMING PREVIOUS WORKFLOW =====")

# Resume the previously interrupted graph
final_state = resolveai_graph.invoke(
    Command(resume=human_decision),
    config=config
)


print("\n===== FINAL TICKET STATE =====")

print("Human Decision:", final_state["human_review_decision"])

print("Reviewer Note:", final_state["human_review_note"])

print("Final Status:", final_state["status"])
