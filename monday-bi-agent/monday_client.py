import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.monday.com/v2"
API_KEY = os.getenv("MONDAY_API_KEY")

HEADERS = {
    "Authorization": API_KEY,
    "Content-Type": "application/json"
}

def fetch_board_items(board_id, limit=100):
    query = """
    query ($board_id: ID!, $limit: Int!) {
      boards(ids: [$board_id]) {
        name
        items_page(limit: $limit) {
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
        json={
            "query": query,
            "variables": {
                "board_id": board_id,
                "limit": limit
            }
        },
        headers=HEADERS
    )

    response.raise_for_status()
    return response.json()["data"]["boards"][0]
