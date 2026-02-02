import requests

def test_update_todo(url):
    model = "/todo/"
    # Create a new todo item
    payload = {
        "title":"initial title",
        "description":"initial description"
    }
    response = requests.post(f"{url}{model}", json=payload)
    assert response.status_code == 200
    assert "data" in response.json()
    item_id = response.json()["data"]["id"]

    # Complete the created todo item
    response = requests.patch(f'{url}{model}{item_id}/complete')
    assert response.status_code == 200
    assert "data" in response.json()
    completed_item = response.json()["data"]
    assert completed_item["id"] == item_id
    assert completed_item["completed"] is True
    assert completed_item["title"] == payload["title"]
    assert completed_item["description"] == payload["description"]

  