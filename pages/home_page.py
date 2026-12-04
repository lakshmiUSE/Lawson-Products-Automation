from config.config import BASE_URL


class HomePage:

    def __init__(self, page):
        self.page = page

        self.logo = page.get_by_role(
            "img", name="Lawson Products"
        )

        self.shop_all_products = page.get_by_text(
            "Shop All Products", exact=True
        )

    def goto(self):
        return self.page.goto(BASE_URL)

    def get_title(self):
        return self.page.title()