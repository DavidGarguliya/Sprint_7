import allure
from api.order_api import OrderAPI


@allure.epic("Orders API")
@allure.feature("Get orders list")
class TestOrderList:

    @allure.story("Positive")
    @allure.title("Список заказов возвращается корректно")
    def test_orders_list_returns_list(self):

        with allure.step("Отправка запроса на получение списка заказов"):
            response = OrderAPI.list_orders()

        with allure.step("Проверка статус-кода"):
            assert response.status_code == 200

        with allure.step("Проверка структуры ответа"):
            body = response.json()
            assert "orders" in body
            assert isinstance(body["orders"], list)
