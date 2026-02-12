import requests
import allure
import json


class BaseAPI:
    """
    Базовый класс-обёртка над requests.
    Все HTTP-запросы автоматически логируются в Allure.
    """

    @staticmethod
    def _attach_request_response(method, url, response, request_body=None, params=None):

        allure.attach(
            name="Request URL",
            body=url,
            attachment_type=allure.attachment_type.TEXT
        )

        if request_body:
            allure.attach(
                name="Request Body",
                body=json.dumps(request_body, indent=2, ensure_ascii=False),
                attachment_type=allure.attachment_type.JSON
            )

        if params:
            allure.attach(
                name="Query Params",
                body=json.dumps(params, indent=2, ensure_ascii=False),
                attachment_type=allure.attachment_type.JSON
            )

        allure.attach(
            name="Response Status",
            body=str(response.status_code),
            attachment_type=allure.attachment_type.TEXT
        )

        try:
            allure.attach(
                name="Response Body",
                body=json.dumps(response.json(), indent=2, ensure_ascii=False),
                attachment_type=allure.attachment_type.JSON
            )
        except Exception:
            allure.attach(
                name="Response Body (raw)",
                body=response.text,
                attachment_type=allure.attachment_type.TEXT
            )


    @staticmethod
    def post(url, json=None, params=None):

        with allure.step(f"POST {url}"):

            if json is None:
                response = requests.post(url, params=params)
            else:
                response = requests.post(url, json=json, params=params)

            BaseAPI._attach_request_response(
                method="POST",
                url=url,
                response=response,
                request_body=json,
                params=params
            )

            return response


    @staticmethod
    def get(url, params=None):

        with allure.step(f"GET {url}"):

            response = requests.get(url, params=params)

            BaseAPI._attach_request_response(
                method="GET",
                url=url,
                response=response,
                params=params
            )

            return response


    @staticmethod
    def delete(url):

        with allure.step(f"DELETE {url}"):

            response = requests.delete(url)

            BaseAPI._attach_request_response(
                method="DELETE",
                url=url,
                response=response
            )

            return response


    @staticmethod
    def put(url, json=None, params=None):

        with allure.step(f"PUT {url}"):

            response = requests.put(url, json=json, params=params)

            BaseAPI._attach_request_response(
                method="PUT",
                url=url,
                response=response,
                request_body=json,
                params=params
            )

            return response
