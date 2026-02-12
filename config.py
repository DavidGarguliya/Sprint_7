BASE_URL = 'https://qa-scooter.praktikum-services.ru/'  # Базовый URL стенда, к которому ходят все HTTP‑запросы

# --- Эндпоинты для сущности "Курьер" ---
CREATE_COURIER = f'{BASE_URL}api/v1/courier'            # POST: создание нового курьера
LOGIN_COURIER = f'{BASE_URL}api/v1/courier/login'       # POST: логин курьера (получение id)
DELETE_COURIER = f'{BASE_URL}api/v1/courier/{{courier_id}}'  # DELETE: удаление курьера по его id

# --- Эндпоинты для сущности "Заказ" ---
CREATE_ORDER = f'{BASE_URL}api/v1/orders'               # POST: создание нового заказа
ACCEPT_ORDER = f'{BASE_URL}api/v1/orders/accept/{{order_id}}'  # PUT: принять заказ курьером
ORDERS_LIST = f'{BASE_URL}api/v1/orders'                # GET: получить список заказов
TRACK_ORDER = f'{BASE_URL}api/v1/orders/track'          # GET: получить информацию о заказе по треку

