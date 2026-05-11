import allure
import requests
import urls


@allure.feature("Список заказов")
class TestOrderList:
    @allure.title("Получение списка заказов возвращает список")
    def test_get_order_list_returns_orders(self):
        response = requests.get(urls.GET_ORDERS)
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
