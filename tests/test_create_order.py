import pytest
from api.order_api import OrderAPI
from data.order_data import base_order_payload


@pytest.mark.parametrize("color", [
    ["BLACK"],
    ["GREY"],
    ["BLACK", "GREY"],
    []
])
def test_create_order(color):
    payload = base_order_payload.copy()
    payload["color"] = color

    response = OrderAPI.create(payload)

    assert response.status_code == 201

    body = response.json()
    assert "track" in body
    assert isinstance(body["track"], int)
