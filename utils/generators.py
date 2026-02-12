import random
import string
import allure


@allure.step("Генерация случайной строки длиной {length}")
def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


@allure.step("Формирование payload для создания курьера")
def generate_courier_payload():
    payload = {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }

    # прикрепляем payload в отчет
    allure.attach(
        str(payload),
        name="Courier payload",
        attachment_type=allure.attachment_type.TEXT
    )

    return payload
