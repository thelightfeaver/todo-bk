import requests


def test_root(url):
    response = requests.get(f"{url}/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Database API"}
