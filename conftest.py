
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

