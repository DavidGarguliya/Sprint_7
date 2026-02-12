import requests

class BaseAPI:
    """
    Базовый класс-обёртка над requests:
    здесь собраны статические методы для типичных HTTP-операций (GET, POST, DELETE, PUT).
    """

    
    @staticmethod
    def post(url, json=None, params=None):
        if json is None:
            return requests.post(url, params=params)
        return requests.post(url, json=json, params=params)

    @staticmethod
    def get(url, params=None):
        """
        Отправка GET-запроса.

        :param url: полный URL эндпоинта
        :param params: query-параметры (dict)
        :return: объект Response
        """
        return requests.get(url, params=params)

    @staticmethod
    def delete(url):
        """
        Отправка DELETE-запроса.

        :param url: полный URL эндпоинта
        :return: объект Response
        """
        return requests.delete(url)

    @staticmethod
    def put(url, json=None, params=None):
        """
        Отправка PUT-запроса.

        :param url: полный URL эндпоинта
        :param json: тело запроса (dict), если нужно
        :param params: query-параметры (dict), если нужны
        :return: объект Response
        """
        return requests.put(url, json=json, params=params)

