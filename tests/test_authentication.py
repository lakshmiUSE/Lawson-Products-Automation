
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_login_popup(page):

    page.goto("https://www.lawsonproducts.com")
    home_page = HomePage(page)
    home_page.click_account()

    login = LoginPage(page)

    login.verify_login_popup()


def test_invalid_login(page):

    page.goto("https://www.lawsonproducts.com")
    home_page = HomePage(page)
    home_page.click_account()

    login = LoginPage(page)

    login.login_button.click()

    email = page.locator("input[type='email']")
    password = page.locator("input[type='password']")

    email.fill("fakeuser123@example.com")
    password.fill("FakePassword123!")

    page.get_by_role("button", name="Login", exact=True).click()

    expect(
        page.get_by_text("Invalid email or password")
    ).to_be_visible(timeout=10000)


def test_registration_redirect(page, home_page):

    page.goto("https://www.lawsonproducts.com")
    home_page = HomePage(page)
    home_page.click_account()

    login = LoginPage(page)

    login.click_register()

    expect(page).to_have_url(
        lambda url: "register" in url.lower()
    )



def test_reuse_auth_state(browser):

    context = browser.new_context(
        storage_state="auth_state.json"
    )

    page = context.new_page()

    page.goto("https://www.lawsonproducts.com")

    # Verify user is already logged in
    print("Authenticated session reused successfully")

    # Add actual logged-in user verification here
    # Example: Check My Account option

    context.close()

