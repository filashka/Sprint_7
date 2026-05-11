import requests
import random
import string
import urls


def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def register_new_courier_and_return_login_password():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(urls.CREATE_COURIER, data=payload)
    if response.status_code == 201:
        return [login, password, first_name]
    return []


def login_courier(login, password):
    payload = {
        "login": login,
        "password": password
    }
    response = requests.post(urls.LOGIN_COURIER, data=payload)
    if response.status_code == 200:
        return response.json().get("id")
    return None


def delete_courier(courier_id):
    response = requests.delete(f"{urls.DELETE_COURIER}{courier_id}")
    return response


def create_order(body):
    response = requests.post(urls.CREATE_ORDER, json=body)
    return response

def cancle_order(order_id):
    response = requests.put(urls.CANCLE_ORDER, data={"track": order_id})
    return response
