import pytest
from fastapi.testclient import TestClient

from orderlab.api import create_app


@pytest.fixture
def client():
    with TestClient(create_app()) as client:
        yield client


def test_create_and_get(client):
    r = client.post("/orders", json={"price": 10000, "quantity": 2})
    assert r.status_code == 201
    assert r.json() == {"id": 1, "subtotal": 20000}
    g = client.get("/orders/1")
    assert g.status_code == 200
    assert g.json() == r.json()


@pytest.mark.parametrize("price,quantity", [(100, 0), (-1, 1), (1, -1)])
def test_invalid_input(client, price, quantity):
    response = client.post("/orders", json={"price": price, "quantity": quantity})
    assert response.status_code == 422
    assert "detail" in response.json()


def test_not_found(client):
    response = client.get("/orders/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_new_app_has_no_orders(client):
    assert client.get("/orders/1").status_code == 404


def test_zero_price_and_sequential_ids(client):
    for order_id in (1, 2):
        response = client.post("/orders", json={"price": 0, "quantity": 1})
        assert response.json() == {"id": order_id, "subtotal": 0}
