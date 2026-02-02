import requests

def test_get_a_todo(url):
    # First, create a new todo item to ensure there is something to get
    todo_data = {
        "title": "Test Todo",
        "description": "This is a test todo item."
    }
    create_response = requests.post(f"{url}/todo/", json=todo_data)
    assert create_response.status_code == 200
    created_todo = create_response.json()["data"]
    item_id = created_todo["id"]

    # Now, get the created todo item by its ID
    get_response = requests.get(f"{url}/todo/{item_id}")
    assert get_response.status_code == 200
    fetched_todo = get_response.json()["data"]

    # Verify that the fetched todo matches the created one
    assert fetched_todo["id"] == created_todo["id"]
    assert fetched_todo["title"] == created_todo["title"]
    assert fetched_todo["description"] == created_todo["description"]