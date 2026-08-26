import requests
import time


def test_add_unique_card():
    base_url = "http://localhost:3000"

    # 1 Login through API
    login_payload = {
        "email": "rajkumartestemail@gmail.com",
        "password": "rajkumartestpassword"
    }

    login_response = requests.post(
        f"{base_url}/rest/user/login",
        json=login_payload
    )

    assert login_response.status_code == 200

    token = login_response.json()["authentication"]["token"]

    # 2 Generate unique card details
    unique_value = str(int(time.time()))[-10:]

    card_number = int("4" + unique_value + "00000")

    card_payload = {
        "fullName": f"Test User {unique_value}",
        "cardNum": card_number,
        "expMonth": "12",
        "expYear": "2081"
    }

    # 3 Add card
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        f"{base_url}/api/Cards",
        json=card_payload,
        headers=headers
    )

    # 4 Verify card was added successfully
    assert response.status_code in [200, 201]

    response_data = response.json()

    assert response_data["data"]["fullName"] == card_payload["fullName"]
    assert response_data["data"]["cardNum"] == card_payload["cardNum"]