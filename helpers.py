"""Вспомогательные функции для тестов API Яндекс Самокат."""
import random
import string

import requests

from config import BASE_URL

# Ожидаемые тексты сообщений об ошибках API (для проверки конкретного текста в message)
# API может возвращать расширенный текст, проверяем вхождение
MESSAGE_DUPLICATE_LOGIN = "Этот логин уже используется"
MESSAGE_INSUFFICIENT_DATA_CREATE = "Недостаточно данных для создания учетной записи"
MESSAGE_INSUFFICIENT_DATA_LOGIN = "Недостаточно данных для входа"
MESSAGE_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"


def generate_random_string(length: int) -> str:
    """Генерирует строку из букв нижнего регистра заданной длины."""
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def register_new_courier_and_return_login_password():
    """
    Регистрирует нового курьера и возвращает [login, password, first_name].
    Если регистрация не удалась, возвращает пустой список.
    """
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name,
    }
    response = requests.post(f"{BASE_URL}/courier", data=payload)
    if response.status_code == 201:
        return [login, password, first_name]
    return []


def delete_courier(courier_id) -> None:
    """Удаляет курьера по id (для очистки после тестов)."""
    requests.delete(f"{BASE_URL}/courier/{courier_id}")


def get_default_order_payload():
    """Возвращает тело запроса по умолчанию для создания заказа (без цвета)."""
    return {
        "firstName": "Тест",
        "lastName": "Тестов",
        "address": "Москва, ул. Тестовая, 1",
        "metroStation": "4",
        "phone": "+79991234567",
        "rentTime": 3,
        "deliveryDate": "2025-02-20",
        "comment": "Тестовый заказ",
    }


def get_order_payload_with_color(color):
    """
    Возвращает тело заказа с заданным цветом.
    color: ["BLACK"], ["GREY"], ["BLACK", "GREY"] или None (поле color не передаётся).
    """
    payload = get_default_order_payload().copy()
    if color is not None:
        payload["color"] = color
    else:
        payload.pop("color", None)
    return payload
