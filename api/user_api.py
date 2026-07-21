import allure
import requests

from urls import (
    CREATE_USER_URL,
    LOGIN_USER_URL,
    USER_URL,
)


@allure.step("Создать пользователя")
def create_user(user_data):
    return requests.post(
        CREATE_USER_URL,
        json=user_data,
    )


@allure.step("Авторизовать пользователя")
def login_user(user_data):
    return requests.post(
        LOGIN_USER_URL,
        json=user_data,
    )


@allure.step("Изменить данные пользователя")
def update_user(user_data, token=None):
    headers = {}

    if token:
        headers["Authorization"] = token

    return requests.patch(
        USER_URL,
        headers=headers,
        json=user_data,
    )


@allure.step("Удалить пользователя")
def delete_user(token):
    return requests.delete(
        USER_URL,
        headers={"Authorization": token},
    )
