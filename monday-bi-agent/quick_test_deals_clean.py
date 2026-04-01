import os
from dotenv import load_dotenv

from monday_client import fetch_board_items
from data_cleaner import board_items_to_df, clean_deals

load_dotenv()

board = fetch_board_items(os.getenv("DEALS_BOARD_ID"))
raw_df = board_items_to_df(board)
clean_df = clean_deals(raw_df)

print("\n--- CLEAN DEALS DATA ---")
print(clean_df.head())
print("\n--- DTYPES ---")
print(clean_df.dtypes)
