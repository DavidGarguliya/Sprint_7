import pytest
import allure
from api.courier_api import CourierAPI
from utils.generators import generate_courier_payload
from api.response import Response


class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_cleanup):
        payload = generate_courier_payload()
        response = CourierAPI.create(payload)

        assert response.status_code == 201
        assert response.json() == Response.RESPONSES["COURIER_CREATE"][201]

        login_response = CourierAPI.login({
            "login": payload["login"],
            "password": payload["password"]
        })
        courier_id = login_response.json()["id"]
        courier_cleanup.append(courier_id)


    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier(self, courier_cleanup):
        payload = generate_courier_payload()

        CourierAPI.create(payload)
        response = CourierAPI.create(payload)

        assert response.status_code == 409

        body = response.json()
        assert body["message"] == Response.RESPONSES["COURIER_CREATE"][409]["message"]
        assert body["code"] == 409

        login_response = CourierAPI.login({
            "login": payload["login"],
            "password": payload["password"]
        })
        courier_cleanup.append(login_response.json()["id"])


    @allure.title("Нельзя создать курьера без логина")
    def test_create_courier_without_login(self):
        payload = generate_courier_payload()
        payload.pop("login")

        response = CourierAPI.create(payload)

        assert response.status_code == 400
        body = response.json()
        assert body["message"] == Response.RESPONSES["COURIER_CREATE"][400]["message"]
        assert body["code"] == 400


    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password(self):
        payload = generate_courier_payload()
        payload.pop("password")

        response = CourierAPI.create(payload)

        assert response.status_code == 400
        body = response.json()
        assert body["message"] == Response.RESPONSES["COURIER_CREATE"][400]["message"]
        assert body["code"] == 400


    @allure.title("Нельзя создать курьера без обязательных полей")
    def test_create_courier_without_required_fields(self):
        payload = {"firstName": "Ivan"}

        response = CourierAPI.create(payload)

        assert response.status_code == 400
        body = response.json()
        assert body["message"] == Response.RESPONSES["COURIER_CREATE"][400]["message"]
        assert body["code"] == 400
