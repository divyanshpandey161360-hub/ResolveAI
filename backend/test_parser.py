
from langchain_core.output_parsers import PydanticOutputParser

from app.schemas.ticket import TicketClassification


# Create the parser
parser = PydanticOutputParser(
    pydantic_object=TicketClassification
)


# Generate formatting instructions
format_instructions = parser.get_format_instructions()

print("FORMAT INSTRUCTIONS:")
print(format_instructions)


# Test parsing a sample JSON response
sample_response = """
{
    "category": "payment",
    "priority": "high",
    "sentiment": "frustrated",
    "issue_summary": "Payment deducted but order not placed",
    "requires_escalation": false,
    "escalation_reason": null
}
"""

result = parser.parse(sample_response)

print("\nPARSED PYTHON OBJECT:")
print(result)

print("\nINDIVIDUAL FIELDS:")
print(result.category)
print(result.priority)
print(result.sentiment)
