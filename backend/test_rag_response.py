
from app.chains.response_generator import generate_customer_response


# Customer's original query
query = """
My order was supposed to arrive three days ago,
but the tracking status has not changed.
What should I do?
"""


# Generate the response
result = generate_customer_response(
    query=query,
    k=3
)


# Display the generated response
print("\n===== GENERATED CUSTOMER RESPONSE =====")

print(result["answer"])


# Display the supporting sources
print("\n===== RETRIEVED SOURCES =====")

for source in result["sources"]:

    print(source)
