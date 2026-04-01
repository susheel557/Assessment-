import os
from dotenv import load_dotenv

from insight_engine import work_orders_summary



from monday_client import fetch_board_items
from data_cleaner import board_items_to_df, clean_work_orders

load_dotenv()

WORK_ORDERS_BOARD_ID = os.getenv("WORK_ORDERS_BOARD_ID")

if not WORK_ORDERS_BOARD_ID:
    raise RuntimeError("WORK_ORDERS_BOARD_ID not found in .env")

# =========================
# Fetch data from monday.com
# =========================

board_data = fetch_board_items(WORK_ORDERS_BOARD_ID)

# =========================
# Raw DataFrame
# =========================

raw_df = board_items_to_df(board_data)
print("\n--- RAW DATA ---")
print(raw_df.head())
print(raw_df.dtypes)

# =========================
# Clean DataFrame
# =========================

clean_df = clean_work_orders(raw_df)
print("\n--- CLEAN DATA ---")
print(clean_df.head())
print(clean_df.dtypes)

print("\n--- INSIGHTS ---")
print(work_orders_summary(clean_df))

