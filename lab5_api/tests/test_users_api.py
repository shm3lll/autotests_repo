import os
import re

import pytest
import requests

BASE_URL = os.environ.get("BASE_URL", "https://jsonplaceholder.typicode.com")
TIMEOUT = 10

USER_FIELDS = ["id", "name", "username", "email", "address", "phone", "website", "company"]
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

NEW_USER = {
    "name": "Varvara Sokolova",
    "username": "vsokolova",
    "email": "varvara@example.com",
}
UPDATED_USER = {
    "id": 1,
    "name": "Varvara Sokolova",
    "username": "Bret",
    "email": "varvara@example.com",
}


def test_get_user_status_headers_and_time():
    response = requests.get(f"{BASE_URL}/users/1", timeout=TIMEOUT)
    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    assert response.elapsed.total_seconds() < 2


def test_get_user_structure_and_types():
    user = requests.get(f"{BASE_URL}/users/1", timeout=TIMEOUT).json()
    for field in USER_FIELDS:
        assert field in user, f"нет поля {field}"
    assert isinstance(user["id"], int)
    assert isinstance(user["name"], str)
    assert "city" in user["address"]
    assert "lat" in user["address"]["geo"] and "lng" in user["address"]["geo"]


def test_get_user_values():
    user = requests.get(f"{BASE_URL}/users/1", timeout=TIMEOUT).json()
    assert user["id"] == 1
    assert user["username"] == "Bret"
    assert EMAIL_RE.match(user["email"])


@pytest.mark.parametrize("user_id", [1, 5, 10])
def test_get_user_by_id(user_id):
    response = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
    assert response.status_code == 200
    assert response.json()["id"] == user_id


def test_get_missing_user_returns_404():
    response = requests.get(f"{BASE_URL}/users/9999", timeout=TIMEOUT)
    assert response.status_code == 404
    assert response.json() == {}


def test_create_user():
    response = requests.post(f"{BASE_URL}/users", json=NEW_USER, timeout=TIMEOUT)
    assert response.status_code == 201
    assert "application/json" in response.headers["Content-Type"]
    created = response.json()
    assert isinstance(created["id"], int)
    for field, value in NEW_USER.items():
        assert created[field] == value


def test_update_user():
    response = requests.put(f"{BASE_URL}/users/1", json=UPDATED_USER, timeout=TIMEOUT)
    assert response.status_code == 200
    updated = response.json()
    for field in ["id", "name", "username", "email"]:
        assert field in updated
    assert updated["id"] == 1
    assert updated["name"] == UPDATED_USER["name"]
    assert updated["email"] == UPDATED_USER["email"]
