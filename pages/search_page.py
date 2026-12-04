
class SearchPage:

    def __init__(self, page):
        self.page = page

        self.search_box = page.locator(
            "input[placeholder*='What can we help']"
        )

        self.products = page.locator(
            "a[href*='/products/']"
        )

        self.reject_button = page.get_by_role(
            "button",
            name="Reject",
            exact=True
        )

    def search_product(self, keyword):

        if self.reject_button.is_visible():
            self.reject_button.click()

        self.search_box.wait_for(state="visible")

        self.search_box.fill(keyword)
        self.search_box.press("Enter")

        self.page.wait_for_load_state("domcontentloaded")
