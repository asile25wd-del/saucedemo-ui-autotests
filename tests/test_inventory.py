"""Тесты каталога товаров. Соответствуют тест-кейсам TC-10 … TC-14."""
import pytest
from playwright.sync_api import expect

from conftest import login


def get_prices(page):
    """Возвращает список цен товаров в том порядке, в котором они показаны на странице."""
    texts = page.locator(".inventory_item_price").all_inner_texts()  # ["$29.99", "$9.99", ...]
    return [float(text.replace("$", "")) for text in texts]


def test_six_products_are_shown(logged_in_page):
    """TC-10: в каталоге 6 товаров."""
    expect(logged_in_page.locator(".inventory_item")).to_have_count(6)


def test_sort_by_price_low_to_high(logged_in_page):
    """TC-11: сортировка по цене по возрастанию."""
    page = logged_in_page
    page.select_option('[data-test="product-sort-container"]', "lohi")

    prices = get_prices(page)
    assert prices == sorted(prices)


def test_sort_by_name_z_to_a(logged_in_page):
    """TC-12: сортировка по названию Z → A."""
    page = logged_in_page
    page.select_option('[data-test="product-sort-container"]', "za")

    names = page.locator(".inventory_item_name").all_inner_texts()
    assert names == sorted(names, reverse=True)


@pytest.mark.xfail(reason="Известный дефект BUG-002: у problem_user сортировка не работает")
def test_sort_for_problem_user(page):
    """TC-14: тест падает из-за найденного бага, поэтому помечен xfail (ожидаемое падение)."""
    login(page, "problem_user")
    page.select_option('[data-test="product-sort-container"]', "lohi")

    prices = get_prices(page)
    assert prices == sorted(prices)
