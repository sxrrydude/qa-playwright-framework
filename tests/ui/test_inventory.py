
from playwright.sync_api import expect


def test_inventory_title(inventory_page):
    expect(inventory_page.title).to_have_text("Products")


def test_products_count(inventory_page):
    expect(inventory_page.products).to_have_count(6)


def test_add_product_to_cart(inventory_page):
    inventory_page.add_backpack_to_cart()

    expect(inventory_page.cart_badge).to_have_text("1")
