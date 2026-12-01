import pytest
from playwright.sync_api import sync_playwright
from config.config import BASE_URL, TIMEOUT


@pytest.fixture(params=["chromium", "firefox", "webkit"])
def page(request):

    with sync_playwright() as p:

        browser_type = getattr(p, request.param)

        browser = browser_type.launch(headless=False)

        browser_context = browser.new_context()

        page = browser_context.new_page()

        page.set_default_timeout(TIMEOUT)

        page.goto(BASE_URL)

        yield page

        browser.close()



        


