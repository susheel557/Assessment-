from insight_engine import (
    work_orders_without_deals,
    operational_summary,
)

from query_parser import parse_query



def answer_question(question: str, joined_df):
    q = question.lower()
    signals = parse_query(question)


    # Normalize synonyms
    pipeline_terms = ["pipeline", "deal", "deals"]
    execution_terms = ["executed", "completed", "execution", "work"]

    # -------------------------
    # Revenue-related questions
    # -------------------------
    if signals["mentions_revenue"]:

        summary = operational_summary(joined_df)
        total = summary["total_revenue_executed"]
        risk = summary["revenue_without_deals"]

        # Revenue risk / pipeline gap
        if "risk" in q or "without" in q or "pipeline" in q:
            if risk == total:
                return (
                    f"All executed revenue ({risk:.2f}) is currently at risk because "
                    f"none of the executed work orders are backed by deals in the pipeline."
                )
            else:
                return (
                    f"Revenue at risk is {risk:.2f} out of a total executed revenue of "
                    f"{total:.2f}."
                )

        # Total revenue executed
        return (
            f"Total revenue executed so far is {total:.2f}. "
            f"{'None of this revenue is currently backed by pipeline deals.' if risk == total else ''}"
        )

    # ----------------------------------------
    # Executed work without pipeline / deals
    # ----------------------------------------
    if signals["mentions_execution"] and signals["mentions_pipeline"]:

        df = work_orders_without_deals(joined_df)

        executed_df = df[
            df["execution_status"].str.contains("completed|executed", na=False)
        ]

        return (
            f"There are {len(executed_df)} executed work orders without pipeline backing. "
            f"Examples:\n{executed_df.head().to_string(index=False)}"
        )

    # ------------------------------
    # Generic work orders without deals
    # ------------------------------
    if "work" in q and "deal" in q:
        df = work_orders_without_deals(joined_df)
        return (
            f"There are {len(df)} work orders without associated deals. "
            f"Top examples:\n{df.head().to_string(index=False)}"
        )

    # ------------------------------
    # Summary / status
    # ------------------------------
    if signals["mentions_summary"]:

        return operational_summary(joined_df)

    # ------------------------------
    # Fallback
    # ------------------------------
    return (
        "I can help with questions about revenue, work orders, "
        "pipeline/deals, and operational risk. "
        "Please clarify your question."
    )


