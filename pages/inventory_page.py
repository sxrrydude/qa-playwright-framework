
from playwright.sync_api import Page


class InventoryPage:

    def __init__(self, page: Page):
        self.page = page

        self.title = page.locator('[data-test="title"]')
        self.products = page.locator('[data-test="inventory-item"]')
        self.backpack_button = page.locator(
            '[data-test="add-to-cart-sauce-labs-backpack"]'
        )
        self.cart_badge = page.locator(
            '[data-test="shopping-cart-badge"]'
        )
        self.cart_link = page.locator(
            '[data-test="shopping-cart-link"]'
        )

    def add_backpack_to_cart(self):
        self.backpack_button.click()

    def open_cart(self):
        self.cart_link.click()
