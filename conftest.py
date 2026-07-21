import pytest

from api.orders_api import get_ingredients
from api.user_api import (
    create_user,
    delete_user,
)
from helpers import create_random_user


@pytest.fixture
def user_data():
    return create_random_user()


@pytest.fixture
def new_user(user_data):
    response = create_user(user_data)
    token = response.json()["accessToken"]

    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "token": token,
    }

    delete_user(token)


@pytest.fixture
def ingredients():
    response = get_ingredients()
    ingredients_data = response.json()["data"]

    return [
        ingredients_data[0]["_id"],
        ingredients_data[1]["_id"],
    ]
