"""Вспомогательные функции для тестов API Яндекс Самокат."""
import random
import string

import requests

from config import BASE_URL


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
