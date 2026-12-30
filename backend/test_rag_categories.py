from app.rag.retriever import retrieve_relevant_chunks


tests = [
    {
        "category": "refund",
        "query": "My refund was approved but the money has not appeared in my account.",
        "expected": "refund_policy.txt"
    },
    {
        "category": "account_access",
        "query": "I received OTP messages that I did not request and cannot access my account.",
        "expected": "account_security.txt"
    }
]


for test in tests:

    print("\n===== TESTING:", test["category"], "=====")

    documents = retrieve_relevant_chunks(
        query=test["query"],
        k=3,
        category=test["category"]
    )

    sources = list({
        doc.metadata.get("source", "Unknown")
        for doc in documents
    })

    print("Retrieved sources:", sources)

    print("Expected source:", test["expected"])

    if test["expected"] in sources:
        print("RESULT: PASS")
    else:
        print("RESULT: CHECK REQUIRED")