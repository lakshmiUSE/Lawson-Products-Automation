
from playwright.sync_api import expect


class CartPage:

    def __init__(self, page):
        self.page = page

        self.add_to_cart_button = page.locator(
            "button.ais-hit--cart-button"
        ).first

        self.cart_item = page.locator(".cart-item")

        self.quantity_input = page.locator(
            "input[type='number']"
        )

        self.remove_button = page.get_by_role(
            "button", name="Remove"
        )

        self.empty_cart_message = page.get_by_text(
            "Your cart is empty"
        )

    def add_product(self):
        self.add_to_cart_button.click()

    def open_cart(self):
        self.page.goto(
            "https://www.lawsonproducts.com/cart"
        )

    def verify_cart_item(self):
        expect(self.cart_item.first).to_be_visible()

    def update_quantity(self):
        self.quantity_input.fill("2")
        self.quantity_input.press("Enter")

    def remove_product(self):
        self.remove_button.click()

    def verify_empty_cart(self):
        expect(
            self.empty_cart_message
        ).to_be_visible()
