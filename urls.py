BASE_URL = "https://qa-scooter.praktikum-services.ru"

CREATE_COURIER = f"{BASE_URL}/api/v1/courier"
LOGIN_COURIER = f"{BASE_URL}/api/v1/courier/login"
DELETE_COURIER = f"{BASE_URL}/api/v1/courier/"  # + id
CREATE_ORDER = f"{BASE_URL}/api/v1/orders"
GET_ORDERS = f"{BASE_URL}/api/v1/orders"
ACCEPT_ORDER = f"{BASE_URL}/api/v1/orders/accept/"  # + id
GET_ORDER_BY_TRACK = f"{BASE_URL}/api/v1/orders/track"
CANCLE_ORDER = f"{BASE_URL}/api/v1/orders/cancel"
