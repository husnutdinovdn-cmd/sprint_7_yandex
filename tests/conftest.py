"""Фикстуры для тестов API Яндекс Самокат."""
import allure
import pytest
import requests

from config import BASE_URL
from helpers import (
    delete_courier,
    generate_random_string,
    register_new_courier_and_return_login_password,
)

@pytest.fixture
def courier_cleanup():
    """
    Фикстура пост-условия: удаление курьеров после теста.
    Тест или другая фикстура добавляет в список пары (login, password).
    В teardown выполняется логин и удаление каждого курьера.
    """
    to_clean = []
    yield to_clean
    for (login, password) in to_clean:
        with allure.step("Логин курьера для удаления"):
            resp = requests.post(
                f"{BASE_URL}/courier/login",
                data={"login": login, "password": password},
            )
        if resp.status_code == 200:
            body = resp.json()
            if body.get("id") is not None:
                with allure.step("Удаление курьера"):
                    delete_courier(body["id"])


@pytest.fixture
def registered_courier(courier_cleanup):
    """
    Зарегистрированный курьер. После теста курьер удаляется (пост-условие в фикстуре).
    Возвращает (login, password).
    """
    login_pass = register_new_courier_and_return_login_password()
    assert len(login_pass) == 3, "Регистрация курьера не удалась"
    courier_cleanup.append((login_pass[0], login_pass[1]))
    return (login_pass[0], login_pass[1])


@pytest.fixture
def existing_courier(courier_cleanup):
    """
    Предусловие: уже созданный курьер (для теста дубликата).
    Возвращает (login, password, first_name, payload).
    После теста курьер удаляется.
    """
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    payload = {"login": login, "password": password, "firstName": first_name}
    with allure.step("Создание курьера (предусловие)"):
        resp = requests.post(f"{BASE_URL}/courier", data=payload)
    assert resp.status_code == 201, "Не удалось создать курьера для теста дубликата"
    courier_cleanup.append((login, password))
    return (login, password, first_name, payload)
