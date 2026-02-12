import pytest  # Фреймворк для тестирования
from api.courier_api import CourierAPI  # Класс-обёртка над API курьеров
from utils.generators import generate_courier_payload  # Функция для генерации случайных данных курьера


@pytest.fixture
def courier():
    """
    Фикстура, которая:
    1. Создаёт курьера с случайными данными.
    2. Логинит его и получает courier_id.
    3. Передаёт в тесты кортеж (payload, courier_id).
    4. После завершения теста удаляет курьера.
    """
    # Генерируем данные для нового курьера
    payload = generate_courier_payload()

    # Отправляем запрос на создание курьера
    create_response = CourierAPI.create(payload)
    # Здесь мы не делаем assert по create_response,
    # так как сами тесты проверяют разные сценарии.

    # Логинимся под только что созданным курьером
    login_response = CourierAPI.login(payload)
    # Достаём id курьера из ответа API
    courier_id = login_response.json()["id"]

    # Передаём тесту данные курьера и его id
    yield payload, courier_id

    # После выполнения теста удаляем курьера, чтобы не засорять систему
    CourierAPI.delete(courier_id)

@pytest.fixture
def courier_cleanup():
    created_ids = []
    yield created_ids
    for courier_id in created_ids:
        CourierAPI.delete(courier_id)