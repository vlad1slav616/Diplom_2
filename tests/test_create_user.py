import allure
import pytest

from api.user_api import (
    create_user,
    delete_user,
)
from data import (
    USER_ALREADY_EXISTS_ERROR,
    USER_REQUIRED_FIELDS_ERROR,
)


class TestCreateUser:

    @allure.title("Можно создать уникального пользователя")
    def test_create_new_user(self, user_data):
        response = create_user(user_data)
        response_data = response.json()

        try:
            assert response.status_code == 200
            assert response_data["success"] is True
            assert (
                response_data["user"]["email"]
                == user_data["email"]
            )
            assert (
                response_data["user"]["name"]
                == user_data["name"]
            )
            assert "accessToken" in response_data
            assert "refreshToken" in response_data
        finally:
            if response_data.get("accessToken"):
                delete_user(response_data["accessToken"])

    @allure.title("Нельзя создать двух одинаковых пользователей")
    def test_duplicate_user_creation(self, new_user):
        user_data = {
            "email": new_user["email"],
            "password": new_user["password"],
            "name": new_user["name"],
        }

        response = create_user(user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert (
            response.json()["message"]
            == USER_ALREADY_EXISTS_ERROR
        )

    @pytest.mark.parametrize(
        "required_field",
        [
            "email",
            "password",
            "name",
        ],
    )
    @allure.title(
        "Нельзя создать пользователя без обязательного поля"
    )
    def test_create_user_without_required_field(
        self,
        user_data,
        required_field,
    ):
        user_data.pop(required_field)

        response = create_user(user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert (
            response.json()["message"]
            == USER_REQUIRED_FIELDS_ERROR
        )
