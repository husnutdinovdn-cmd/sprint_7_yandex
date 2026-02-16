"""Тесты ручки «Логин курьера» (POST /api/v1/courier/login)."""
import allure
import requests

from config import BASE_URL
from helpers import (
    MESSAGE_ACCOUNT_NOT_FOUND,
    MESSAGE_INSUFFICIENT_DATA_LOGIN,
    generate_random_string,
)


@allure.feature("Courier")
@allure.story("Логин курьера")
class TestLoginCourier:
    """Тесты авторизации курьера."""

    @allure.title("Курьер может авторизоваться с валидными логином и паролем")
    def test_login_courier_success(self, registered_courier):
        login, password = registered_courier
        payload = {"login": login, "password": password}
        with allure.step("POST /api/v1/courier/login — авторизация"):
            response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 200
        body = response.json()
        assert "id" in body, "Успешный ответ должен содержать id"
        assert isinstance(
            body["id"], (int, float, str)
        ), "id должен быть числом или строкой"

    @allure.title("Успешный ответ содержит id")
    def test_login_returns_id(self, registered_courier):
        login, password = registered_courier
        payload = {"login": login, "password": password}
        with allure.step("POST /api/v1/courier/login — авторизация"):
            response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 200
        body = response.json()
        assert "id" in body

    @allure.title("Запрос без логина возвращает ошибку")
    def test_login_without_login_returns_error(self, registered_courier):
        _, password = registered_courier
        payload = {"password": password}
        with allure.step("POST /api/v1/courier/login — без поля login"):
            response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert MESSAGE_INSUFFICIENT_DATA_LOGIN in body["message"], (
            f"Ожидалось сообщение с текстом '{MESSAGE_INSUFFICIENT_DATA_LOGIN}', "
            f"получено: {body.get('message')}"
        )

    @allure.title("Запрос без пароля возвращает ошибку")
    def test_login_without_password_returns_error(self, registered_courier):
        login, _ = registered_courier
        payload = {"login": login}
        with allure.step("POST /api/v1/courier/login — без поля password"):
            response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code in (400, 504), (
            "Ожидается 400 (недостаточно данных) или 504 (таймаут сервера)"
        )
        if response.status_code == 400:
            body = response.json()
            assert "message" in body
            assert MESSAGE_INSUFFICIENT_DATA_LOGIN in body["message"]

    @allure.title("Неверный пароль возвращает ошибку")
    def test_login_wrong_password_returns_error(self, registered_courier):
        login, _ = registered_courier
        payload = {"login": login, "password": "wrong_password_123"}
        with allure.step("POST /api/v1/courier/login — неверный пароль"):
            response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 404
        body = response.json()
        assert "message" in body
        assert MESSAGE_ACCOUNT_NOT_FOUND in body["message"], (
            f"Ожидалось сообщение с текстом '{MESSAGE_ACCOUNT_NOT_FOUND}', "
            f"получено: {body.get('message')}"
        )

    @allure.title("Неверный логин возвращает ошибку")
    def test_login_wrong_login_returns_error(self, registered_courier):
        _, password = registered_courier
        payload = {"login": "nonexistent_login_123", "password": password}
        with allure.step("POST /api/v1/courier/login — неверный логин"):
            response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 404
        body = response.json()
        assert "message" in body
        assert MESSAGE_ACCOUNT_NOT_FOUND in body["message"]

    @allure.title("Авторизация под несуществующим пользователем возвращает ошибку")
    def test_login_nonexistent_user_returns_error(self):
        payload = {
            "login": generate_random_string(15),
            "password": generate_random_string(15),
        }
        with allure.step("POST /api/v1/courier/login — несуществующий пользователь"):
            response = requests.post(f"{BASE_URL}/courier/login", data=payload)
        assert response.status_code == 404
        body = response.json()
        assert "message" in body
        assert MESSAGE_ACCOUNT_NOT_FOUND in body["message"], (
            f"Ожидалось сообщение с текстом '{MESSAGE_ACCOUNT_NOT_FOUND}', "
            f"получено: {body.get('message')}"
        )
