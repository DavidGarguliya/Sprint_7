import pytest
import allure
from api.courier_api import CourierAPI
from utils.generators import generate_courier_payload
from api.response import Response


@allure.epic("Courier API")
@allure.feature("Create courier")
class TestCreateCourier:

    @allure.story("Positive")
    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_cleanup):

        payload = generate_courier_payload()

        with allure.step("Отправка запроса на создание курьера"):
            response = CourierAPI.create(payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 201

        with allure.step("Проверка тела ответа"):
            assert response.json() == Response.RESPONSES["COURIER_CREATE"][201]

        courier_cleanup.append(payload)


    @allure.story("Negative")
    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier(self, existing_courier):

        payload = existing_courier

        with allure.step("Повторная попытка создания того же курьера"):
            response = CourierAPI.create(payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 409

        with allure.step("Проверка тела ошибки"):
            body = response.json()
            expected = Response.RESPONSES["COURIER_CREATE"][409]

            assert body["message"] == expected["message"]
            assert body["code"] == 409


    @allure.story("Negative")
    @allure.title("Нельзя создать курьера без логина")
    def test_create_courier_without_login(self):

        payload = generate_courier_payload()
        payload.pop("login")

        with allure.step("Отправка запроса без логина"):
            response = CourierAPI.create(payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 400

            body = response.json()
            expected = Response.RESPONSES["COURIER_CREATE"][400]

            assert body["message"] == expected["message"]
            assert body["code"] == 400


    @allure.story("Negative")
    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password(self):

        payload = generate_courier_payload()
        payload.pop("password")

        with allure.step("Отправка запроса без пароля"):
            response = CourierAPI.create(payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 400

            body = response.json()
            expected = Response.RESPONSES["COURIER_CREATE"][400]

            assert body["message"] == expected["message"]
            assert body["code"] == 400


    @allure.story("Negative")
    @allure.title("Нельзя создать курьера без обязательных полей")
    def test_create_courier_without_required_fields(self):

        payload = {"firstName": "Ivan"}

        with allure.step("Отправка запроса без обязательных полей"):
            response = CourierAPI.create(payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 400

            body = response.json()
            expected = Response.RESPONSES["COURIER_CREATE"][400]

            assert body["message"] == expected["message"]
            assert body["code"] == 400
