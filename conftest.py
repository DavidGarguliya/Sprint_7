import pytest
import allure
from api.courier_api import CourierAPI
from utils.generators import generate_courier_payload


@pytest.fixture
def courier():
    """
    Фикстура:
    - создаёт курьера
    - логинит его
    - передаёт (payload, courier_id)
    - удаляет после теста
    """

    with allure.step("Генерация данных для курьера"):
        payload = generate_courier_payload()

    with allure.step("Создание курьера через API"):
        create_response = CourierAPI.create(payload)

    with allure.step("Логин созданного курьера"):
        login_response = CourierAPI.login(payload)
        courier_id = login_response.json()["id"]

    with allure.step("Передача курьера в тест"):
        yield payload, courier_id

    with allure.step("Удаление курьера после теста"):
        CourierAPI.delete(courier_id)


@pytest.fixture
def courier_cleanup():
    """
    Фикстура для удаления курьеров,
    созданных внутри теста.
    """

    created_payloads = []

    with allure.step("Инициализация списка курьеров для очистки"):
        pass

    yield created_payloads

    if created_payloads:
        with allure.step("Очистка созданных курьеров"):
            for payload in created_payloads:

                with allure.step(f"Логин курьера {payload['login']}"):
                    login_response = CourierAPI.login({
                        "login": payload["login"],
                        "password": payload["password"]
                    })

                if login_response.status_code == 200:
                    courier_id = login_response.json().get("id")

                    if courier_id:
                        with allure.step(f"Удаление курьера id={courier_id}"):
                            CourierAPI.delete(courier_id)

@pytest.fixture
def existing_courier():

    payload = generate_courier_payload()

    with allure.step("Создание существующего курьера"):
        CourierAPI.create(payload)

    yield payload

    with allure.step("Удаление существующего курьера"):
        login = CourierAPI.login(payload)
        courier_id = login.json()["id"]
        CourierAPI.delete(courier_id)
