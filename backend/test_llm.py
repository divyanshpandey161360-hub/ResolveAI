
from app.config.llm import llm

# Send a test message to the LLM
response = llm.invoke(
    "Explain customer support in one simple sentence."
)

# Print the generated response
print(response.content)