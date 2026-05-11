import allure
import pytest
import requests
import urls
import data


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с цветом: {color}")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_color(self, color):
        body = data.ORDER_BODY.copy()
        body["color"] = color
        response = requests.post(urls.CREATE_ORDER, json=body)
        assert response.status_code == 201
        assert "track" in response.json()
