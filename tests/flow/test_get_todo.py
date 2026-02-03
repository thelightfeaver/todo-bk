import requests


def test_get_todo(url):
    model = "/todo/"
    response = requests.get(f"{url}{model}")
    assert response.status_code == 200
    assert "data" in response.json()
    assert isinstance(response.json()["data"], list)
