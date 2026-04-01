def work_orders_summary(df):
    return {
        "total_work_orders": len(df),
        "completed": (df["execution_status"] == "completed").sum(),
        "not_started": (df["execution_status"] == "not started").sum(),
        "total_revenue": df["revenue"].sum(skipna=True),
        "revenue_at_risk": df.loc[
            df["execution_status"].str.contains("not started|blocked", na=False),
            "revenue"
        ].sum(skipna=True)
    }


def delayed_work_orders(df):
    today = df["end_date"].max()  # simple heuristic
    return df[df["end_date"] < today][["work_order_id", "client", "end_date"]]

def work_orders_without_deals(joined_df):
    return joined_df[joined_df["deal_id"].isna()][
        ["work_order_id", "client", "execution_status", "revenue"]
    ]


def deals_without_work_orders(joined_df):
    return joined_df[
        joined_df["work_order_id"].isna()
    ][["deal_id", "deal_stage", "deal_value", "deal_risk"]]


def revenue_executed_without_deal(joined_df):
    return joined_df.loc[
        joined_df["deal_id"].isna(),
        "revenue"
    ].sum(skipna=True)


def operational_summary(joined_df):
    return {
        "total_work_orders": int(joined_df["work_order_id"].nunique()),
        "executed_work_orders": int(
            joined_df["execution_status"]
            .str.contains("completed|executed", na=False)
            .sum()
        ),
        "total_revenue_executed": float(
            joined_df["revenue"].sum(skipna=True)
        ),
        "revenue_without_deals": float(
            joined_df.loc[
                joined_df["deal_id"].isna(),
                "revenue"
            ].sum(skipna=True)
        ),
    }

