"""Общие настройки и вспомогательные функции для тестов."""
import pytest

PASSWORD = "secret_sauce"


def login(page, username, password=PASSWORD):
    """Открывает страницу входа и входит под указанным пользователем."""
    page.goto("/")
    page.fill('[data-test="username"]', username)
    page.fill('[data-test="password"]', password)
    page.click('[data-test="login-button"]')


@pytest.fixture
def logged_in_page(page):
    """Страница, на которой уже выполнен вход под standard_user."""
    login(page, "standard_user")
    return page
