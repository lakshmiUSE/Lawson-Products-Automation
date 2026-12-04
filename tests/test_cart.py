
import json
from pathlib import Path
from playwright.sync_api import expect
from pages.cart_page import CartPage


# Load test data
file_path = Path(__file__).parent.parent / "test_data" / "cart_data.json"

with open(file_path, "r") as file:
    cart_data = json.load(file)


def login_to_lawson(page):

    page.goto("https://www.lawsonproducts.com/cart")

    email_input = page.get_by_role(
        "textbox", name="Email"
    )

    email_input.fill("jogirajesh448@gmail.com")

    page.get_by_role(
        "button", name="Continue"
    ).click()

    print("Please enter OTP in the browser.")

    # Wait until login page disappears after OTP verification
    expect(
        page.get_by_role("heading", name="Sign in")
    ).not_to_be_visible(timeout=120000)

    print("Login successful!")


def test_add_product_to_cart(page):

    login_to_lawson(page)

    page.goto(cart_data["product_url"])

    cart = CartPage(page)

    cart.add_product()
    cart.open_cart()

    cart.verify_cart_item()


def test_update_and_remove_product(page):

    login_to_lawson(page)

    page.goto(cart_data["product_url"])

    cart = CartPage(page)

    cart.add_product()
    cart.open_cart()

    cart.update_quantity()

    expect(
        page.locator("input[type='number']")
    ).to_have_value("2")

    cart.remove_product()

    cart.verify_empty_cart()


def test_cart_persistence(page):

    login_to_lawson(page)

    page.goto(cart_data["product_url"])

    cart = CartPage(page)

    cart.add_product()

    page.reload()

    cart.open_cart()

    cart.verify_cart_item()


def test_checkout_page(page):

    login_to_lawson(page)

    page.goto(cart_data["product_url"])

    cart = CartPage(page)

    cart.add_product()
    cart.open_cart()

    checkout_button = page.get_by_role(
        "button", name="Checkout"
    )

    expect(checkout_button).to_be_visible()

    checkout_button.click()

    expect(page).not_to_have_url(
        cart_data["product_url"]
    )

    print("Checkout page opened successfully")
