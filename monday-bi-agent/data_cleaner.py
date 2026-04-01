import pandas as pd

# =========================
# Raw → Clean transformation
# =========================

# Explicit schema mapping for WORK ORDERS board
# (column IDs come from monday.com API output)
WORK_ORDERS_SCHEMA = {
    "item_name": "work_order_id",
    "status": "execution_status",
    "text_mkzv4exm": "client",
    "numeric_mkzvb3qw": "revenue",
    "date_mkzvdhe4": "start_date",
    "date_mkzvdy8w": "end_date",
}

DEALS_SCHEMA = {
    "item_name": "deal_id",
    "numeric_mkzv6w9n": "deal_value",
    "color_mkzvys94": "deal_stage",
    "status": "deal_risk",
    "date4": "close_date",
}



def board_items_to_df(board_data: dict) -> pd.DataFrame:
    """
    Convert raw monday.com board JSON → raw pandas DataFrame
    """
    rows = []

    items = board_data["items_page"]["items"]

    for item in items:
        row = {"item_name": item["name"]}
        for col in item["column_values"]:
            row[col["id"]] = col["text"]
        rows.append(row)

    return pd.DataFrame(rows)


def clean_work_orders(raw_df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply business semantics + type normalization
    """
    df = raw_df.copy()

    # Rename technical column IDs → business names
    df = df.rename(columns=WORK_ORDERS_SCHEMA)

    # Revenue → numeric
    if "revenue" in df.columns:
        df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")

    # Dates → datetime
    if "start_date" in df.columns:
        df["start_date"] = pd.to_datetime(df["start_date"], errors="coerce")

    if "end_date" in df.columns:
        df["end_date"] = pd.to_datetime(df["end_date"], errors="coerce")

    # Normalize execution status
    if "execution_status" in df.columns:
        df["execution_status"] = (
            df["execution_status"]
            .fillna("unknown")
            .str.lower()
            .str.strip()
        )

    return df

def clean_deals(raw_df):
    df = raw_df.copy()

    # Rename columns
    df = df.rename(columns=DEALS_SCHEMA)

    # Deal value → numeric
    if "deal_value" in df.columns:
        df["deal_value"] = pd.to_numeric(df["deal_value"], errors="coerce")

    # Close date → datetime
    if "close_date" in df.columns:
        df["close_date"] = pd.to_datetime(df["close_date"], errors="coerce")

    # Normalize stage & risk
    if "deal_stage" in df.columns:
        df["deal_stage"] = (
            df["deal_stage"]
            .fillna("unknown")
            .str.lower()
            .str.strip()
        )

    if "deal_risk" in df.columns:
        df["deal_risk"] = (
            df["deal_risk"]
            .fillna("unknown")
            .str.lower()
            .str.strip()
        )

    return df

