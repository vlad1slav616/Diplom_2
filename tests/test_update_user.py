import allure
import pytest

from api.user_api import update_user
from data import UNAUTHORIZED_ERROR
from helpers import create_random_user


class TestUpdateUser:

    @pytest.mark.parametrize(
        "updated_field",
        [
            "email",
            "password",
            "name",
        ],
    )
    @allure.title(
        "Авторизованный пользователь может изменить свои данные"
    )
    def test_update_user_with_authorization(
        self,
        new_user,
        updated_field,
    ):
        new_data = create_random_user()

        response = update_user(
            {updated_field: new_data[updated_field]},
            new_user["token"],
        )

        assert response.status_code == 200
        assert response.json()["success"] is True

        if updated_field != "password":
            assert (
                response.json()["user"][updated_field]
                == new_data[updated_field]
            )

    @pytest.mark.parametrize(
        "updated_field",
        [
            "email",
            "password",
            "name",
        ],
    )
    @allure.title(
        "Неавторизованный пользователь не может изменить данные"
    )
    def test_update_user_without_authorization(
        self,
        updated_field,
    ):
        new_data = create_random_user()

        response = update_user({
            updated_field: new_data[updated_field]
        })

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert (
            response.json()["message"]
            == UNAUTHORIZED_ERROR
        )
