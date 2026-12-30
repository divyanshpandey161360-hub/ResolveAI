
from app.agents.state import ResolveAIState


def route_after_classification(state: ResolveAIState):

    # Check whether the ticket requires escalation
    if state["escalation_required"]:

        return "escalate"

    # Otherwise, proceed towards RAG
    return "resolve"
