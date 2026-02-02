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

    # Update the created todo item
    updated_payload = {
        "title":"updated title",
        "description":"updated description"
    }
    response = requests.put(f'{url}{model}{item_id}', json=updated_payload)
    assert response.status_code == 200
    assert "data" in response.json()
    updated_item = response.json()["data"]
    
    # Verify that the todo item was updated correctly
    assert updated_item["id"] == item_id
    assert updated_item["title"] == updated_payload["title"]
    assert updated_item["description"] == updated_payload["description"]