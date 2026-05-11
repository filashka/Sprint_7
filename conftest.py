import pytest
import helpers
import data
import urls
import requests


@pytest.fixture
def courier():
    courier_data = helpers.register_new_courier_and_return_login_password()
    yield courier_data
    if courier_data:
        courier_id = helpers.login_courier(courier_data[0], courier_data[1])
        if courier_id:
            helpers.delete_courier(courier_id)


@pytest.fixture
def courier_with_id():
    courier_data = helpers.register_new_courier_and_return_login_password()
    courier_id = None
    if courier_data:
        courier_id = helpers.login_courier(courier_data[0], courier_data[1])
    yield courier_data, courier_id
    if courier_id:
        helpers.delete_courier(courier_id)


@pytest.fixture
def order():
    body = data.ORDER_BODY.copy()
    body["color"] = ["BLACK"]
    response = helpers.create_order(body)
    track = response.json().get("track")
    yield track


@pytest.fixture
def order_with_id():
    body = data.ORDER_BODY.copy()
    body["color"] = ["BLACK"]
    response = helpers.create_order(body)
    track = response.json().get("track")
    # Get order id by track
    order_response = requests.get(urls.GET_ORDER_BY_TRACK, params={"t": track})
    order_id = order_response.json().get("order", {}).get("id")
    yield track, order_id
    helpers.cancle_order(order_id)
