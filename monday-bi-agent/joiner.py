import pandas as pd

def join_deals_work_orders(deals_df: pd.DataFrame, work_orders_df: pd.DataFrame):
    """
    Join deals and work orders on normalized deal/work_order IDs
    """

    # Normalize IDs (DEAL1 → DEAL001)
    deals_df = deals_df.copy()
    work_orders_df = work_orders_df.copy()

    deals_df["join_id"] = deals_df["deal_id"].str.upper().str.strip()
    work_orders_df["join_id"] = (
        work_orders_df["work_order_id"]
        .str.upper()
        .str.replace("DEAL", "DEAL")
        .str.strip()
    )

    joined = pd.merge(
        work_orders_df,
        deals_df,
        on="join_id",
        how="left",
        suffixes=("_work", "_deal")
    )

    return joined
