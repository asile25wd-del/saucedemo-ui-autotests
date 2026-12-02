"""Тесты авторизации. Соответствуют тест-кейсам TC-01 … TC-08."""
import re

import pytest
from playwright.sync_api import expect

from conftest import login


def test_login_with_valid_credentials(page):
    """TC-01: вход с верными данными открывает каталог."""
    login(page, "standard_user")

    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.locator(".title")).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, error_text",
    [
        ("standard_user", "wrong_password", "Username and password do not match"),  # TC-02
        ("", "secret_sauce", "Username is required"),                               # TC-03
        ("standard_user", "", "Password is required"),                              # TC-04
        ("locked_out_user", "secret_sauce", "this user has been locked out"),       # TC-05
        ("STANDARD_USER", "secret_sauce", "Username and password do not match"),    # TC-06
    ],
)
def test_login_with_invalid_data_shows_error(page, username, password, error_text):
    """Негативные проверки: при неверных данных вход не выполняется и показана ошибка."""
    login(page, username, password)

    expect(page.locator('[data-test="error"]')).to_contain_text(error_text)
    expect(page).not_to_have_url(re.compile(r".*/inventory\.html"))


def test_logout(logged_in_page):
    """TC-07: выход из системы возвращает на страницу входа."""
    page = logged_in_page
    page.click("#react-burger-menu-btn")
    page.click("#logout_sidebar_link")

    expect(page.locator('[data-test="login-button"]')).to_be_visible()


def test_inventory_not_available_without_login(page):
    """TC-08: каталог нельзя открыть по прямой ссылке без входа."""
    page.goto("/inventory.html")

    expect(page.locator('[data-test="error"]')).to_be_visible()
    expect(page.locator('[data-test="login-button"]')).to_be_visible()
