import allure
import pytest
import requests
import urls
import helpers


@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, courier):
        payload = {
            "login": courier[0],
            "password": courier[1]
        }
        response = requests.post(urls.LOGIN_COURIER, data=payload)
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Авторизация без поля login возвращает ошибку")
    def test_login_without_login_field_returns_error(self):
        payload = {
            "password": helpers.generate_random_string(10)
        }
        response = requests.post(urls.LOGIN_COURIER, data=payload)
        assert response.status_code == 400

    @allure.title("Авторизация без поля password возвращает ошибку")
    def test_login_without_password_field_returns_error(self):
        payload = {
            "login": helpers.generate_random_string(10)
        }
        response = requests.post(urls.LOGIN_COURIER, data=payload)
        assert response.status_code in [400, 504]

    @allure.title("Авторизация с неверным логином возвращает ошибку")
    def test_login_with_wrong_login_returns_error(self, courier):
        payload = {
            "login": courier[0] + "wrong",
            "password": courier[1]
        }
        response = requests.post(urls.LOGIN_COURIER, data=payload)
        assert response.status_code == 404

    @allure.title("Авторизация с неверным паролем возвращает ошибку")
    def test_login_with_wrong_password_returns_error(self, courier):
        payload = {
            "login": courier[0],
            "password": courier[1] + "wrong"
        }
        response = requests.post(urls.LOGIN_COURIER, data=payload)
        assert response.status_code == 404

    @allure.title("Авторизация несуществующего курьера возвращает ошибку")
    def test_login_nonexistent_courier_returns_error(self):
        payload = {
            "login": helpers.generate_random_string(10),
            "password": helpers.generate_random_string(10)
        }
        response = requests.post(urls.LOGIN_COURIER, data=payload)
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json()["message"]
