
from app.chains.ticket_classifier import classify_ticket


# Sample customer complaint
ticket = """
My payment was deducted from my bank account,
but my order was never placed.

I have been waiting for three days
and nobody has resolved my issue.
"""


# Run the classification chain
result = classify_ticket(ticket)


# Display the structured output
print("\n===== TICKET CLASSIFICATION =====")

print("Category:", result.category)
print("Priority:", result.priority)
print("Sentiment:", result.sentiment)
print("Issue Summary:", result.issue_summary)

print("Requires Escalation:", result.requires_escalation)
print("Escalation Reason:", result.escalation_reason)


# Display the complete Pydantic object as JSON
print("\n===== COMPLETE JSON OUTPUT =====")
print(result.model_dump_json(indent=4))
