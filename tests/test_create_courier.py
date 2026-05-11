import allure
import pytest
import requests
import urls
import helpers


@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title("Курьера можно создать")
    def test_create_courier_success(self):
        login = helpers.generate_random_string(10)
        password = helpers.generate_random_string(10)
        first_name = helpers.generate_random_string(10)
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(urls.CREATE_COURIER, data=payload)
        assert response.status_code == 201
        assert response.json()["ok"] is True
        courier_id = helpers.login_courier(login, password)
        if courier_id:
            helpers.delete_courier(courier_id)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_returns_conflict(self, courier):
        payload = {
            "login": courier[0],
            "password": courier[1],
            "firstName": courier[2]
        }
        response = requests.post(urls.CREATE_COURIER, data=payload)
        assert response.status_code == 409

    @allure.title("Нельзя создать курьера без логина")
    def test_create_courier_without_login_returns_error(self):
        payload = {
            "password": helpers.generate_random_string(10),
            "firstName": helpers.generate_random_string(10)
        }
        response = requests.post(urls.CREATE_COURIER, data=payload)
        assert response.status_code == 400

    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password_returns_error(self):
        payload = {
            "login": helpers.generate_random_string(10),
            "firstName": helpers.generate_random_string(10)
        }
        response = requests.post(urls.CREATE_COURIER, data=payload)
        assert response.status_code == 400

    @allure.title("Создание курьера с логином, который уже есть, возвращает ошибку")
    def test_create_courier_with_existing_login_returns_error(self, courier):
        payload = {
            "login": courier[0],
            "password": helpers.generate_random_string(10),
            "firstName": helpers.generate_random_string(10)
        }
        response = requests.post(urls.CREATE_COURIER, data=payload)
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json()["message"]
