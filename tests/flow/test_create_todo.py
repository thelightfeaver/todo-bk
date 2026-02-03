import requests


def test_create_todo(url):
    model = "/todo/"
    payload = {
        "title": "Test Todo",
        "description": "This is a test todo item",
    }
    response = requests.post(f"{url}{model}", json=payload)
    assert response.status_code == 200
    assert "data" in response.json()
    data = response.json()["data"]
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
