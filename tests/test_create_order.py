import pytest
import allure
from api.order_api import OrderAPI
from data.order_data import base_order_payload


@allure.epic("Orders API")
@allure.feature("Create order")
class TestCreateOrder:

    @allure.story("Positive")
    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order(self, color):

        payload = base_order_payload.copy()
        payload["color"] = color

        with allure.step(f"Отправка запроса на создание заказа с цветом: {color}"):
            response = OrderAPI.create(payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 201

        with allure.step("Проверка тела ответа"):
            body = response.json()
            assert "track" in body
            assert isinstance(body["track"], int)
