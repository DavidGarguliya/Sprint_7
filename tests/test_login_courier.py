import allure
from api.courier_api import CourierAPI
from api.response import Response


@allure.epic("Courier API")
@allure.feature("Login courier")
class TestLoginCourier:

    @allure.story("Positive")
    @allure.title("Курьер может залогиниться")
    def test_login_success(self, existing_courier):

        payload = existing_courier

        with allure.step("Отправка запроса на логин"):
            response = CourierAPI.login(payload)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 200

        with allure.step("Проверка тела ответа"):
            body = response.json()
            assert "id" in body
            assert isinstance(body["id"], int)


    @allure.story("Negative")
    @allure.title("Неверный пароль")
    def test_login_with_wrong_password(self, existing_courier):

        payload = existing_courier

        wrong_payload = {
            "login": payload["login"],
            "password": "wrongpassword"
        }

        with allure.step("Отправка запроса с неверным паролем"):
            response = CourierAPI.login(wrong_payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 404

            body = response.json()
            expected = Response.RESPONSES["COURIER_LOGIN"][404]

            assert body["message"] == expected["message"]
            assert body["code"] == 404


    @allure.story("Negative")
    @allure.title("Неверный логин")
    def test_login_with_wrong_login(self):

        payload = {
            "login": "non_existing_login",
            "password": "123456"
        }

        with allure.step("Отправка запроса с несуществующим логином"):
            response = CourierAPI.login(payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 404

            body = response.json()
            expected = Response.RESPONSES["COURIER_LOGIN"][404]

            assert body["message"] == expected["message"]
            assert body["code"] == 404


    @allure.story("Negative")
    @allure.title("Логин без указания логина")
    def test_login_without_login(self):

        payload = {
            "password": "123456"
        }

        with allure.step("Отправка запроса без логина"):
            response = CourierAPI.login(payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 400

            body = response.json()
            expected = Response.RESPONSES["COURIER_LOGIN"][400]

            assert body["message"] == expected["message"]
            assert body["code"] == 400


    @allure.story("Negative")
    @allure.title("Логин с пустым паролем")
    def test_login_without_password(self, existing_courier):

        payload = existing_courier

        invalid_payload = {
            "login": payload["login"],
            "password": ""
        }

        with allure.step("Отправка запроса с пустым паролем"):
            response = CourierAPI.login(invalid_payload)

        with allure.step("Проверка ошибки"):
            assert response.status_code == 400

            body = response.json()
            expected = Response.RESPONSES["COURIER_LOGIN"][400]

            assert body["message"] == expected["message"]
            assert body["code"] == 400
