import os
from dotenv import load_dotenv

from monday_client import fetch_board_items
from data_cleaner import (
    board_items_to_df,
    clean_work_orders,
    clean_deals,
)
from joiner import join_deals_work_orders

load_dotenv()

# Fetch + clean work orders
wo_board = fetch_board_items(os.getenv("WORK_ORDERS_BOARD_ID"))
wo_df = clean_work_orders(board_items_to_df(wo_board))

# Fetch + clean deals
deals_board = fetch_board_items(os.getenv("DEALS_BOARD_ID"))
deals_df = clean_deals(board_items_to_df(deals_board))

# Join
joined_df = join_deals_work_orders(deals_df, wo_df)

print(joined_df.head())
print(joined_df.dtypes)


from insight_engine import (
    work_orders_without_deals,
    operational_summary,
)

print("\n--- WORK ORDERS WITHOUT DEALS ---")
print(work_orders_without_deals(joined_df))

print("\n--- OPERATIONAL SUMMARY ---")
print(operational_summary(joined_df))

