from api.base_api import BaseAPI  # Импорт базового HTTP‑клиента
from config import *              # Импортируем все константы URL из config.py


class CourierAPI:
    """
    Класс-обёртка над HTTP-эндпоинтами для работы с курьерами.
    Здесь определены методы create / login / delete, которые ходят в соответствующие API.
    """

    @staticmethod
    def create(payload):
        """
        Создать курьера.

        :param payload: тело запроса с данными курьера (dict)
        :return: Response от сервера
        """
        return BaseAPI.post(CREATE_COURIER, json=payload)

    @staticmethod
    def login(payload):
        """
        Залогинить курьера.

        :param payload: словарь с login/password
        :return: Response, в теле которого ожидаем id курьера
        """
        return BaseAPI.post(LOGIN_COURIER, json=payload)

    @staticmethod
    def delete(courier_id):
        """
        Удалить курьера по его id.

        :param courier_id: идентификатор курьера, полученный после логина
        :return: Response от сервера
        """
        # Подставляем id в шаблон URL (DELETE_COURIER содержит {courier_id})
        url = DELETE_COURIER.format(courier_id=courier_id)
        return BaseAPI.delete(url)

