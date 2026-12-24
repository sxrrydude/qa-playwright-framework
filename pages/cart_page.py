

from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.title = page.locator('[data-test="title"]')

        self.cart_list = page.locator('[data-test="cart-list"]')

        self.cart_items = self.cart_list.locator(
            '[data-test="inventory-item"]'
        )

        self.item_name = self.cart_items.locator(
            '[data-test="inventory-item-name"]'
        )

        self.item_price = self.cart_items.locator(
            '[data-test="inventory-item-price"]'
        )

        self.item_quantity = self.cart_items.locator(
            '[data-test="item-quantity"]'
        )

        self.remove_button = self.cart_list.locator(
            '[data-test="remove-sauce-labs-backpack"]'
        )

        self.checkout_button = page.locator(
            '[data-test="checkout"]'
        )

        self.continue_shopping_button = page.locator(
            '[data-test="continue-shopping"]'
        )

    def remove_backpack(self):
        self.remove_button.click()

    def checkout(self):
        self.checkout_button.click()

    def continue_shopping(self):
        self.continue_shopping_button.click()



