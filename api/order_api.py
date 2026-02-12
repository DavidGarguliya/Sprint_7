import allure
from api.base_api import BaseAPI
from config import *


class OrderAPI:
    """
    Бизнес-обёртка над эндпоинтами заказов.
    """

    @staticmethod
    def create(payload):
        """
        Создать новый заказ.
        """
        with allure.step("OrderAPI: Создание заказа"):
            return BaseAPI.post(CREATE_ORDER, json=payload)


    @staticmethod
    def list_orders(params=None):
        """
        Получить список заказов.
        """
        with allure.step("OrderAPI: Получение списка заказов"):
            return BaseAPI.get(ORDERS_LIST, params=params)


    @staticmethod
    def accept(order_id, courier_id):
        """
        Принять заказ курьером.
        """
        url = ACCEPT_ORDER.format(order_id=order_id)

        with allure.step(f"OrderAPI: Принятие заказа id={order_id} курьером id={courier_id}"):
            return BaseAPI.put(url, params={"courierId": courier_id})


    @staticmethod
    def track(track_number):
        """
        Получить заказ по номеру трека.
        """
        with allure.step(f"OrderAPI: Получение заказа по треку {track_number}"):
            return BaseAPI.get(TRACK_ORDER, params={"t": track_number})
