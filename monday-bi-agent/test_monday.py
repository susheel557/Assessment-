import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.monday.com/v2"
API_KEY = os.getenv("MONDAY_API_KEY")
BOARD_ID = os.getenv("WORK_ORDERS_BOARD_ID")

print("API KEY LOADED:", API_KEY is not None)
print("BOARD ID:", BOARD_ID)

headers = {
    "Authorization": API_KEY,
    "Content-Type": "application/json"
}

query = """
query ($board_id: ID!) {
  boards(ids: [$board_id]) {
    name
    items_page(limit: 5) {
      items {
        name
        column_values {
          id
          text
          type
        }
      }
    }
  }
}
"""


response = requests.post(
    API_URL,
    json={"query": query, "variables": {"board_id": BOARD_ID}},
    headers=headers
)

print(response.json())
