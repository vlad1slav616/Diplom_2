import allure
import requests

from urls import (
    INGREDIENTS_URL,
    ORDERS_URL,
)


@allure.step("Получить ингредиенты")
def get_ingredients():
    return requests.get(INGREDIENTS_URL)


@allure.step("Создать заказ")
def create_order(order_data, token=None):
    headers = {}

    if token:
        headers["Authorization"] = token

    return requests.post(
        ORDERS_URL,
        headers=headers,
        json=order_data,
    )


@allure.step("Получить заказы пользователя")
def get_user_orders(token=None):
    headers = {}

    if token:
        headers["Authorization"] = token

    return requests.get(
        ORDERS_URL,
        headers=headers,
    )
