import requests


def test_delete_todo(url):
    model = "/todo/"
    payload = {
        "title": "good time",
        "description": "take your time nobody is waiting for you",
    }
    response = requests.post(f"{url}{model}", json=payload)
    assert response.status_code == 200
    assert "data" in response.json()
    item_id = response.json()["data"]["id"]

    response = requests.delete(f"{url}{model}{item_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Todo item deleted successfully"
