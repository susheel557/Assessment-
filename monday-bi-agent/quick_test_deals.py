import os
from dotenv import load_dotenv

from monday_client import fetch_board_items
from data_cleaner import board_items_to_df

load_dotenv()

DEALS_BOARD_ID = os.getenv("DEALS_BOARD_ID")

if not DEALS_BOARD_ID:
    raise RuntimeError("DEALS_BOARD_ID not found in .env")

# =========================
# Fetch DEALS board (RAW)
# =========================

board = fetch_board_items(DEALS_BOARD_ID)
raw_df = board_items_to_df(board)

print("\n--- RAW DEALS DATA ---")
print(raw_df.head())
print("\n--- DTYPES ---")
print(raw_df.dtypes)
