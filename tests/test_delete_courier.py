import allure
import pytest
import requests
import urls
import helpers


@allure.feature("Удаление курьера")
class TestDeleteCourier:
    @allure.title("Успешное удаление курьера")
    def test_delete_courier_success(self):
        courier_data = helpers.register_new_courier_and_return_login_password()
        courier_id = helpers.login_courier(courier_data[0], courier_data[1])
        response = requests.delete(f"{urls.DELETE_COURIER}{courier_id}")
        assert response.status_code == 200
        assert response.json()["ok"] is True

    @allure.title("Удаление курьера без id возвращает ошибку")
    def test_delete_courier_without_id_returns_error(self):
        response = requests.delete(urls.DELETE_COURIER)
        assert response.status_code in [400, 404]

    @allure.title("Удаление курьера с несуществующим id возвращает ошибку")
    def test_delete_courier_with_nonexistent_id_returns_error(self):
        response = requests.delete(f"{urls.DELETE_COURIER}999999")
        assert response.status_code == 404
