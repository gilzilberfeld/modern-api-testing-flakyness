import requests
from datetime import datetime

BASE_URL = "http://localhost:5000"


def setup_module():
   requests.post(f"{BASE_URL}/reset")

def test_create_order_appears_in_today_orders():
    order_response = requests.post(f"{BASE_URL}/orders", json={
        "book_id": "book-1",
        "user_id": 1
    })
    assert order_response.status_code == 201
    created_order = order_response.json()
    order_id = created_order["id"]

    # Get today's orders - expect our order to be there
    today_response = requests.get(f"{BASE_URL}/orders/today")
    assert today_response.status_code == 200
    today_orders = today_response.json()

    # FLAKY: This assumes "today" means the same thing to us and the server
    order_ids = [o["id"] for o in today_orders]
    assert order_id in order_ids, f"Order {order_id} not found in today's orders!"


def test_order_date_format_matches_expected():

    order_response = requests.post(f"{BASE_URL}/orders", json={
        "book_id": "book-2",
        "user_id": 1
    })
    assert order_response.status_code == 201
    order = order_response.json()

    # FLAKY: Assumes server date matches local machine's date
    expected_date = datetime.now().strftime("%Y-%m-%d")

    # FLAKY: Assumes ISO format and that dates match
    assert order["created_at"].startswith(expected_date), \
        f"Expected order date to start with {expected_date}, got {order['created_at']}"
