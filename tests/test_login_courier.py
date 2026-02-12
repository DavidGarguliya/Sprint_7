import allure
from api.courier_api import CourierAPI
from api.response import Response


class TestLoginCourier:

    @allure.title("Курьер может залогиниться")
    def test_login_success(self, courier):
        payload, _ = courier

        response = CourierAPI.login(payload)

        assert response.status_code == 200
        body = response.json()

        assert "id" in body
        assert isinstance(body["id"], int)


    @allure.title("Неверный пароль")
    def test_login_with_wrong_password(self, courier):
        payload, _ = courier

        wrong_payload = {
            "login": payload["login"],
            "password": "wrongpassword"
        }

        response = CourierAPI.login(wrong_payload)

        assert response.status_code == 404
        body = response.json()

        assert body["message"] == Response.RESPONSES["COURIER_LOGIN"][404]["message"]
        assert body["code"] == 404


    @allure.title("Неверный логин")
    def test_login_with_wrong_login(self):
        payload = {
            "login": "non_existing_login",
            "password": "123456"
        }

        response = CourierAPI.login(payload)

        assert response.status_code == 404
        body = response.json()

        assert body["message"] == Response.RESPONSES["COURIER_LOGIN"][404]["message"]
        assert body["code"] == 404


    @allure.title("Без логина")
    def test_login_without_login(self):
        payload = {
            "password": "123456"
        }

        response = CourierAPI.login(payload)

        assert response.status_code == 400
        body = response.json()

        assert body["message"] == Response.RESPONSES["COURIER_LOGIN"][400]["message"]
        assert body["code"] == 400


    @allure.title("Без пароля")
    def test_login_without_password(self, courier):
        payload, _ = courier

        payload = {
            "login": payload["login"],
            "password": ""   # вместо отсутствия поля
        }

        response = CourierAPI.login(payload)

        assert response.status_code == 400
        body = response.json()

        assert body["message"] == Response.RESPONSES["COURIER_LOGIN"][400]["message"]
        assert body["code"] == 400
