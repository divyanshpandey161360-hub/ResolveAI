
from langchain_core.output_parsers import PydanticOutputParser

from app.config.llm import llm
from app.prompts.ticket_prompts import ticket_classification_prompt
from app.schemas.ticket import TicketClassification


# Step 1: Create the output parser
parser = PydanticOutputParser(
    pydantic_object=TicketClassification
)


# Step 2: Generate formatting instructions
format_instructions = parser.get_format_instructions()


# Step 3: Connect all components using LCEL
ticket_classifier_chain = (
    ticket_classification_prompt
    | llm
    | parser
)


# Step 4: Create a reusable function
def classify_ticket(ticket: str) -> TicketClassification:

    result = ticket_classifier_chain.invoke({
        "ticket": ticket,
        "format_instructions": format_instructions
    })

    return result
