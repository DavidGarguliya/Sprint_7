from api.order_api import OrderAPI


def test_orders_list_returns_list():
    response = OrderAPI.list_orders()

    assert response.status_code == 200

    body = response.json()
    assert "orders" in body
    assert isinstance(body["orders"], list)
