import allure
import pytest
import requests
import urls
import data
import helpers


@allure.feature("Получить заказ по номеру")
class TestGetOrder:

    @allure.title("Успешное получение заказа по трек-номеру")
    def test_get_order_by_track_success(self, order):
        response = requests.get(urls.GET_ORDER_BY_TRACK, params={"t": order})
        assert response.status_code == 200
        assert "order" in response.json()

    @allure.title("Запрос без номера заказа возвращает ошибку")
    def test_get_order_without_track_returns_error(self):
        response = requests.get(urls.GET_ORDER_BY_TRACK)
        assert response.status_code == 400

    @allure.title("Запрос с несуществующим номером заказа возвращает ошибку")
    def test_get_order_with_nonexistent_track_returns_error(self):
        response = requests.get(urls.GET_ORDER_BY_TRACK, params={"t": 999999})
        assert response.status_code == 404
