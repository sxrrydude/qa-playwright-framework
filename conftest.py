from playwright.sync_api import expect
from pages.cart_page import CartPage
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open()

    return login


@pytest.fixture
def inventory_page(login_page):
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(login_page.page)

    return inventory

@pytest.fixture
def cart_page(inventory_page):
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    expect(cart.page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )

    expect(cart.cart_items).to_have_count(1)

    return cart

