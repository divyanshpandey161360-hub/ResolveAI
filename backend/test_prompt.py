
from app.prompts.ticket_prompts import ticket_classification_prompt

# Sample customer complaint
ticket = """
My payment was deducted but my order was not placed.
I have been waiting for three days.
"""

# Insert the complaint into the prompt template
prompt_value = ticket_classification_prompt.invoke({
    "ticket": ticket
})

# Display the generated messages
for message in prompt_value.to_messages():

    print("\n", message.type.upper())
    print(message.content)
