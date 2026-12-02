"""Тесты корзины и оформления заказа. Соответствуют тест-кейсам TC-15 … TC-20."""
from playwright.sync_api import expect

CART_BADGE = ".shopping_cart_badge"


def add_to_cart(page, product_id):
    """Нажимает «Add to cart» у товара. product_id, например, 'sauce-labs-backpack'."""
    page.click(f'[data-test="add-to-cart-{product_id}"]')


def go_to_checkout(page, first_name="Ivan", last_name="Petrov", postal_code="190000"):
    """Из каталога: корзина → Checkout → заполнить форму → Continue."""
    page.click(".shopping_cart_link")
    page.click('[data-test="checkout"]')
    page.fill('[data-test="firstName"]', first_name)
    page.fill('[data-test="lastName"]', last_name)
    page.fill('[data-test="postalCode"]', postal_code)
    page.click('[data-test="continue"]')


def test_add_product_to_cart(logged_in_page):
    """TC-15: товар добавляется в корзину, счётчик показывает 1."""
    page = logged_in_page
    add_to_cart(page, "sauce-labs-backpack")

    expect(page.locator(CART_BADGE)).to_have_text("1")
    expect(page.locator('[data-test="remove-sauce-labs-backpack"]')).to_be_visible()


def test_remove_product_from_cart(logged_in_page):
    """TC-16: товар удаляется из корзины, счётчик исчезает."""
    page = logged_in_page
    add_to_cart(page, "sauce-labs-backpack")
    page.click(".shopping_cart_link")
    page.click('[data-test="remove-sauce-labs-backpack"]')

    expect(page.locator(".cart_item")).to_have_count(0)
    expect(page.locator(CART_BADGE)).to_have_count(0)


def test_successful_checkout(logged_in_page):
    """TC-18: полный сценарий покупки."""
    page = logged_in_page
    add_to_cart(page, "sauce-labs-backpack")
    go_to_checkout(page)
    page.click('[data-test="finish"]')

    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")


def test_checkout_without_postal_code(logged_in_page):
    """TC-19: без индекса оформление не продолжается."""
    page = logged_in_page
    add_to_cart(page, "sauce-labs-backpack")
    go_to_checkout(page, postal_code="")

    expect(page.locator('[data-test="error"]')).to_contain_text("Postal Code is required")


def test_item_total_is_correct(logged_in_page):
    """TC-20: сумма товаров на шаге Overview: 29.99 + 9.99 = 39.98."""
    page = logged_in_page
    add_to_cart(page, "sauce-labs-backpack")   # $29.99
    add_to_cart(page, "sauce-labs-bike-light") # $9.99
    go_to_checkout(page)

    expect(page.locator(".summary_subtotal_label")).to_contain_text("$39.98")
