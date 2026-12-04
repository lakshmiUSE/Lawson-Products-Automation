
from playwright.sync_api import expect


class LoginPage:

    def __init__(self, page):
        self.page = page

        self.login_title = page.get_by_text(
            "Login to your Lawson Products account"
        )

        self.login_button = page.get_by_role(
            "button", name="Login", exact=True
        )

        self.register_button = page.get_by_role(
            "button", name="Register an Account"
        )

    def verify_login_popup(self):
        expect(self.login_title).to_be_visible()
        expect(self.login_button).to_be_visible()
        expect(self.register_button).to_be_visible()

    def click_register(self):
        self.register_button.click()


   