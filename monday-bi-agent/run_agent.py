import os
from dotenv import load_dotenv

from monday_client import fetch_board_items
from data_cleaner import (
    board_items_to_df,
    clean_work_orders,
    clean_deals,
)
from joiner import join_deals_work_orders
from agent import answer_question

load_dotenv()

# -----------------------
# Load & prepare data
# -----------------------

work_orders = clean_work_orders(
    board_items_to_df(
        fetch_board_items(os.getenv("WORK_ORDERS_BOARD_ID"))
    )
)

deals = clean_deals(
    board_items_to_df(
        fetch_board_items(os.getenv("DEALS_BOARD_ID"))
    )
)

joined_df = join_deals_work_orders(deals, work_orders)

print("\n✅ Agent ready. Ask founder-style questions.")
print("Type 'exit' to quit.\n")

# -----------------------
# Interactive agent loop
# -----------------------

while True:
    question = input("❓ Question: ").strip()

    if question.lower() in {"exit", "quit"}:
        print("👋 Exiting agent.")
        break

    answer = answer_question(question, joined_df)
    print("\n🤖 Answer:")
    print(answer)
    print("-" * 50)
