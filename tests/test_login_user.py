import allure
import pytest

from api.user_api import login_user
from data import WRONG_LOGIN_DATA_ERROR


class TestLoginUser:

    @allure.title("Пользователь может авторизоваться")
    def test_login_user(self, new_user):
        login_data = {
            "email": new_user["email"],
            "password": new_user["password"],
        }

        response = login_user(login_data)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert (
            response.json()["user"]["email"]
            == new_user["email"]
        )
        assert (
            response.json()["user"]["name"]
            == new_user["name"]
        )
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @pytest.mark.parametrize(
        "incorrect_field",
        [
            "email",
            "password",
        ],
    )
    @allure.title(
        "Нельзя авторизоваться с неверным логином или паролем"
    )
    def test_login_with_incorrect_data(
        self,
        new_user,
        incorrect_field,
    ):
        login_data = {
            "email": new_user["email"],
            "password": new_user["password"],
        }
        login_data[incorrect_field] = "wrong_data"

        response = login_user(login_data)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert (
            response.json()["message"]
            == WRONG_LOGIN_DATA_ERROR
        )
