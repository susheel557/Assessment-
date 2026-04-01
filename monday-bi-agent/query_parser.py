def parse_query(question: str) -> dict:
    """
    Lightweight query parser for founder-style questions.

    Extracts high-level intent signals that the agent can
    route on deterministically.
    """
    q = question.lower()

    return {
        "mentions_revenue": "revenue" in q,
        "mentions_pipeline": any(term in q for term in ["pipeline", "deal", "deals"]),
        "mentions_execution": any(term in q for term in ["executed", "completed", "execution", "work"]),
        "mentions_summary": any(term in q for term in ["summary", "status", "operations"]),
    }
