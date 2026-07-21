import allure

from api.orders_api import create_order
from data import INGREDIENTS_REQUIRED_ERROR


class TestCreateOrder:

    @allure.title(
        "Авторизованный пользователь может создать заказ"
    )
    def test_create_order_with_authorization(
        self,
        new_user,
        ingredients,
    ):
        order_data = {
            "ingredients": ingredients
        }

        response = create_order(
            order_data,
            new_user["token"],
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "name" in response.json()
        assert "number" in response.json()["order"]

    @allure.title(
        "Неавторизованный пользователь может создать заказ"
    )
    def test_create_order_without_authorization(
        self,
        ingredients,
    ):
        order_data = {
            "ingredients": ingredients
        }

        response = create_order(order_data)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "name" in response.json()
        assert "number" in response.json()["order"]

    @allure.title("Можно создать заказ с ингредиентами")
    def test_create_order_with_ingredients(
        self,
        ingredients,
    ):
        order_data = {
            "ingredients": ingredients
        }

        response = create_order(order_data)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Нельзя создать заказ без ингредиентов")
    def test_create_order_without_ingredients(self):
        order_data = {
            "ingredients": []
        }

        response = create_order(order_data)

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert (
            response.json()["message"]
            == INGREDIENTS_REQUIRED_ERROR
        )

    @allure.title(
        "Нельзя создать заказ с неверным хешем ингредиента"
    )
    def test_create_order_with_incorrect_hash(self):
        order_data = {
            "ingredients": ["incorrect_hash"]
        }

        response = create_order(order_data)

        assert response.status_code == 500
        assert response.text
