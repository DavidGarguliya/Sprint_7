import random  # Модуль для работы со случайными значениями
import string  # Модуль с предопределёнными наборами символов (буквы, цифры и т.д.)


def generate_random_string(length=10):
    """
    Сгенерировать случайную строку из строчных латинских букв.

    :param length: длина генерируемой строки, по умолчанию 10
    :return: строка из случайных символов (str)
    """
    # На каждой позиции выбираем случайную букву из string.ascii_lowercase
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


def generate_courier_payload():
    """
    Сформировать тело запроса для создания курьера
    с полностью случайными login/password/firstName.

    :return: dict с данными курьера
    """
    return {
        "login": generate_random_string(),      # случайный логин
        "password": generate_random_string(),   # случайный пароль
        "firstName": generate_random_string()   # случайное имя
    }

