# 🛴 Sprint_7 — API тестирование сервиса «Яндекс Самокат»
Автоматизированное тестирование REST API учебного сервиса **Яндекс Самокат**.

Проект реализован в рамках практики API-тестирования с использованием Python и pytest.

---

## 🔧 Стек

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pytest](https://img.shields.io/badge/Pytest-Framework-green)
![Requests](https://img.shields.io/badge/Requests-HTTP-orange)
![Allure](https://img.shields.io/badge/Allure-Reporting-red)

* Python 3.x
* pytest
* requests
* allure-pytest

---

# 📂 Структура проекта

```
Sprint_7/
│
├── api/                  # Методы работы с API
│   ├── base_api.py
│   ├── courier_api.py
│   ├── order_api.py
│   └── response.py       # Контракт ожидаемых ответов
│
├── data/                 # Тестовые данные
│   ├── courier_data.py
│   └── order_data.py
│
├── utils/
│   └── generators.py     # Генерация случайных данных
│
├── tests/                # Тестовые классы
│   ├── test_create_courier.py
│   ├── test_login_courier.py
│   ├── test_create_order.py
│   └── test_orders_list.py
│
├── conftest.py           # Фикстуры
└── README.md
```

---

# ✅ Покрытие тестами

## Основная часть

### 1️⃣ Создание курьера

* Успешное создание
* Нельзя создать двух одинаковых
* Проверка обязательных полей
* Проверка кода ответа
* Проверка тела ответа

### 2️⃣ Логин курьера

* Успешная авторизация
* Неверный логин
* Неверный пароль
* Отсутствие обязательных полей

### 3️⃣ Создание заказа

Параметризованные тесты:

* Цвет BLACK
* Цвет GREY
* Оба цвета
* Без цвета
* Проверка наличия `track`

### 4️⃣ Получение списка заказов

* Проверка возврата списка `orders`

---

# 🧪 Особенности реализации

* Все тесты независимы
* Тестовые данные создаются перед тестом
* После выполнения выполняется очистка данных
* Ответы сервера валидируются по статус-коду и полю `message`
* Контракт ответов централизован в `response.py`

---

# 🚀 Установка и запуск

## 1. Создание виртуального окружения

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

## 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

Если `requirements.txt` отсутствует:

```bash
pip install pytest requests allure-pytest
```

---

## ▶ Запуск тестов

```bash
pytest -v
```

---

# 📊 Генерация отчёта Allure

### Запуск тестов с генерацией результатов:

```bash
pytest --alluredir=allure-results
```

### Формирование отчёта:

```bash
allure generate allure-results -o allure-report --clean
```

### Открытие отчёта:

```bash
allure open allure-report
```

В репозиторий загружается только папка `allure-report`.

---

# 🧹 Очистка тестовых данных

Удаление созданных курьеров реализовано через фикстуру `courier_cleanup` в `conftest.py`.

---

# ⚠ Известные особенности

* Запрос логина с полностью пустым телом может возвращать `504` (особенность стенда).
* В тестах используется проверка поля `code`, так как сервер возвращает его в теле ошибки.

---

# 📌 Итог

Проект покрывает ключевые API сценарии и демонстрирует:

* работу с REST API
* негативное тестирование
* архитектурную организацию автотестов
* генерацию отчётности
* работу с тестовыми данными
✔ Allure-отчёт

---


### 👨‍💻 Автор

Давид Гаргулия | API Automation QA Practice Project
