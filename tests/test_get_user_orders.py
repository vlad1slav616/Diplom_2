import allure

from api.orders_api import (
    create_order,
    get_user_orders,
)
from data import UNAUTHORIZED_ERROR


class TestGetUserOrders:

    @allure.title(
        "Авторизованный пользователь может получить свои заказы"
    )
    def test_get_orders_with_authorization(
        self,
        new_user,
        ingredients,
    ):
        order_data = {
            "ingredients": ingredients
        }
        create_order(
            order_data,
            new_user["token"],
        )

        response = get_user_orders(new_user["token"])

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "orders" in response.json()
        assert len(response.json()["orders"]) > 0
        assert "total" in response.json()
        assert "totalToday" in response.json()

    @allure.title(
        "Неавторизованный пользователь не может получить заказы"
    )
    def test_get_orders_without_authorization(self):
        response = get_user_orders()

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert (
            response.json()["message"]
            == UNAUTHORIZED_ERROR
        )
