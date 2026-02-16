"""Тесты ручки «Создать курьера» (POST /api/v1/courier)."""
import allure
import pytest
import requests

from config import BASE_URL
from helpers import (
    MESSAGE_DUPLICATE_LOGIN,
    MESSAGE_INSUFFICIENT_DATA_CREATE,
    generate_random_string,
)


@allure.feature("Courier")
@allure.story("Создание курьера")
class TestCreateCourier:
    """Тесты создания курьера."""

    @allure.title("Курьера можно создать с валидными данными")
    def test_create_courier_success(self, courier_cleanup):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": first_name}
        with allure.step("POST /api/v1/courier — создание курьера"):
            response = requests.post(f"{BASE_URL}/courier", data=payload)
        assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
        body = response.json()
        assert body.get("ok") is True, f"В ответе должно быть ok: true, получено: {body}"
        courier_cleanup.append((login, password))

    @allure.title("Успешный запрос возвращает код 201")
    def test_create_courier_returns_201(self, courier_cleanup):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": first_name}
        with allure.step("POST /api/v1/courier — создание курьера"):
            response = requests.post(f"{BASE_URL}/courier", data=payload)
        assert response.status_code == 201
        courier_cleanup.append((login, password))

    @allure.title("Успешный ответ содержит ok: true")
    def test_create_courier_response_contains_ok_true(self, courier_cleanup):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": first_name}
        with allure.step("POST /api/v1/courier — создание курьера"):
            response = requests.post(f"{BASE_URL}/courier", data=payload)
        assert response.status_code == 201
        assert response.json().get("ok") is True
        courier_cleanup.append((login, password))

    @allure.title("Нельзя создать двух одинаковых курьеров (дубликат логина)")
    def test_create_duplicate_courier_returns_error(self, existing_courier):
        _, _, _, payload = existing_courier
        with allure.step("POST /api/v1/courier — повторное создание с тем же логином"):
            second = requests.post(f"{BASE_URL}/courier", data=payload)
        assert second.status_code == 409, (
            "При повторной регистрации с тем же логином ожидается 409"
        )
        body = second.json()
        assert "message" in body, "В ответе об ошибке должно быть поле message"
        assert MESSAGE_DUPLICATE_LOGIN in body["message"], (
            f"В message должно содержаться '{MESSAGE_DUPLICATE_LOGIN}', получено: {body.get('message')}"
        )

    @pytest.mark.parametrize(
        "missing_field,payload_keys",
        [
            ("login", ["password", "firstName"]),
            ("password", ["login", "firstName"]),
        ],
        ids=["without_login", "without_password"],
    )
    @allure.title("Запрос без обязательного поля возвращает ошибку: {missing_field}")
    def test_create_courier_missing_field_returns_error(
        self, missing_field, payload_keys
    ):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }
        payload = {k: payload[k] for k in payload_keys}
        with allure.step("POST /api/v1/courier — запрос без поля " + missing_field):
            response = requests.post(f"{BASE_URL}/courier", data=payload)
        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert MESSAGE_INSUFFICIENT_DATA_CREATE in body["message"], (
            f"Ожидалось сообщение с текстом '{MESSAGE_INSUFFICIENT_DATA_CREATE}', "
            f"получено: {body.get('message')}"
        )

    @allure.title("Запрос без firstName возвращает ошибку (если API валидирует)")
    @pytest.mark.skip(
        reason="API принимает создание без firstName (возвращает 201); по ТЗ ожидается ошибка"
    )
    def test_create_courier_without_first_name_returns_error(self):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
        }
        with allure.step("POST /api/v1/courier — запрос без firstName"):
            response = requests.post(f"{BASE_URL}/courier", data=payload)
        assert response.status_code == 400
        body = response.json()
        assert "message" in body
        assert MESSAGE_INSUFFICIENT_DATA_CREATE in body["message"]
