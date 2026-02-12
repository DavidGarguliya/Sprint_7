from api.base_api import BaseAPI  # Базовый HTTP‑клиент
from config import *              # Константы с URL‑ами эндпоинтов


class OrderAPI:
    """
    Класс-обёртка над эндпоинтами, связанными с заказами.
    Содержит методы для создания, получения списка, принятия и трекинга заказа.
    """

    @staticmethod
    def create(payload):
        """
        Создать новый заказ.

        :param payload: тело запроса с данными заказа (dict)
        :return: Response от сервера
        """
        return BaseAPI.post(CREATE_ORDER, json=payload)

    @staticmethod
    def list_orders(params=None):
        """
        Получить список заказов.

        :param params: опциональные query-параметры (dict), например limit/page
        :return: Response, в json ожидаем поле "orders" со списком
        """
        return BaseAPI.get(ORDERS_LIST, params=params)

    @staticmethod
    def accept(order_id, courier_id):
        """
        Принять заказ определённым курьером.

        :param order_id: id заказа
        :param courier_id: id курьера, который принимает заказ
        :return: Response от сервера
        """
        # Подстановкой формируем URL, куда отправляем PUT‑запрос
        url = ACCEPT_ORDER.format(order_id=order_id)
        # id курьера передаём как query‑параметр "courierId"
        return BaseAPI.put(url, params={"courierId": courier_id})

    @staticmethod
    def track(track_number):
        """
        Получить информацию о заказе по номеру трека.

        :param track_number: номер трека заказа
        :return: Response от сервера
        """
        return BaseAPI.get(TRACK_ORDER, params={"t": track_number})

