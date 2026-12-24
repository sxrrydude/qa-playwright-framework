
from playwright.sync_api import expect


def test_cart_title(cart_page):
    expect(cart_page.title).to_have_text("Your Cart")


def test_cart_product_name(cart_page):
    expect(cart_page.item_name).to_have_text("Sauce Labs Backpack")


def test_cart_product_price(cart_page):
    expect(cart_page.item_price).to_have_text("$29.99")


def test_cart_product_quantity(cart_page):
    expect(cart_page.item_quantity).to_have_text("1")


def test_remove_product_from_cart(cart_page):
    cart_page.remove_backpack()

    expect(cart_page.cart_items).to_have_count(0)

def test_continue_shopping(cart_page):
    cart_page.continue_shopping()

    expect(cart_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
