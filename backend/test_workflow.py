
from app.agents.workflow import resolveai_graph


def run_resolveai(ticket):

    # Initial State for the new customer ticket
    initial_state = {

        "ticket": ticket,

        "classification": None,

        "escalation_required": False,

        "response": None,

        "sources": [],

        "status": "received"

    }

    # Execute the complete LangGraph workflow
    final_state = resolveai_graph.invoke(initial_state)


    # Display the final results
    print("\n========== RESOLVEAI RESULT ==========")

    print("\nCUSTOMER TICKET:")
    print(final_state["ticket"])

    print("\nCLASSIFICATION:")
    print(final_state["classification"])

    print("\nESCALATION REQUIRED:")
    print(final_state["escalation_required"])

    print("\nFINAL STATUS:")
    print(final_state["status"])

    print("\nGENERATED RESPONSE:")
    print(final_state["response"])

    print("\nRETRIEVED SOURCES:")
    print(final_state["sources"])


# Example 1: Normal delivery complaint
ticket = """
I received OTP messages that I did not request.

I believe someone is trying to access my account.
I cannot access my account anymore.

Please help me immediately.
"""

run_resolveai(ticket)
