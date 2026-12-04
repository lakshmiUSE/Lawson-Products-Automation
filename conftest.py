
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

        page.goto(
            BASE_URL,
            wait_until="domcontentloaded",
            timeout=60000
        )

        yield page

        browser.close()


# Epic 7 - US-7.3 Popup handling
@pytest.fixture
def handle_popups(page):

    popup_selectors = [
        "button[aria-label='Close']",
        ".popup-close",
        ".modal-close"
    ]

    for selector in popup_selectors:

        popup = page.locator(selector).first

        try:
            if popup.is_visible():
                popup.click(timeout=2000)
        except Exception:
            pass

    return page
