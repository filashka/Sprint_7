import allure
import pytest
import requests
import urls
import helpers
import data


@allure.feature("Принять заказ")
class TestAcceptOrder:
    @allure.title("Успешное принятие заказа")
    def test_accept_order_success(self, courier_with_id, order_with_id):
        courier_data, courier_id = courier_with_id
        track, order_id = order_with_id
        response = requests.put(
            f"{urls.ACCEPT_ORDER}{order_id}",
            params={"courierId": courier_id}
        )
        assert response.status_code == 200
        assert response.json()["ok"] is True

    @allure.title("Принятие заказа без id курьера возвращает ошибку")
    def test_accept_order_without_courier_id_returns_error(self, order_with_id):
        track, order_id = order_with_id
        response = requests.put(f"{urls.ACCEPT_ORDER}{order_id}")
        assert response.status_code == 400

    @allure.title("Принятие заказа с неверным id курьера возвращает ошибку")
    def test_accept_order_with_wrong_courier_id_returns_error(self, order_with_id):
        track, order_id = order_with_id
        response = requests.put(
            f"{urls.ACCEPT_ORDER}{order_id}",
            params={"courierId": 999999}
        )
        assert response.status_code == 404

    @allure.title("Принятие заказа без id заказа возвращает ошибку")
    def test_accept_order_without_order_id_returns_error(self, courier_with_id):
        courier_data, courier_id = courier_with_id
        response = requests.put(
            urls.ACCEPT_ORDER,
            params={"courierId": courier_id}
        )
        assert response.status_code in [400, 404]

    @allure.title("Принятие заказа с неверным id заказа возвращает ошибку")
    def test_accept_order_with_wrong_order_id_returns_error(self, courier_with_id):
        courier_data, courier_id = courier_with_id
        response = requests.put(
            f"{urls.ACCEPT_ORDER}999999",
            params={"courierId": courier_id}
        )
        assert response.status_code == 404
