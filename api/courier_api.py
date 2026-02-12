import allure
from api.base_api import BaseAPI
from config import *


class CourierAPI:
    """
    Бизнес-обёртка над HTTP-эндпоинтами курьера.
    """

    @staticmethod
    def create(payload):
        """
        Создать курьера.
        """
        with allure.step("CourierAPI: Создание курьера"):
            return BaseAPI.post(CREATE_COURIER, json=payload)


    @staticmethod
    def login(payload):
        """
        Логин курьера.
        """
        with allure.step("CourierAPI: Логин курьера"):
            return BaseAPI.post(LOGIN_COURIER, json=payload)


    @staticmethod
    def delete(courier_id):
        """
        Удалить курьера по id.
        """
        url = DELETE_COURIER.format(courier_id=courier_id)

        with allure.step(f"CourierAPI: Удаление курьера id={courier_id}"):
            return BaseAPI.delete(url)
