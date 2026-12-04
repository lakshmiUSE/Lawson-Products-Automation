class NavigationPage:

    def __init__(self, page):
        self.page = page

        self.shop_all = page.get_by_text(
            "Shop All Products", exact=True
        )

    def open_menu(self):
        self.shop_all.hover()

    def select_category(self, category):
        self.page.get_by_text(
            category, exact=True
        ).first.click()

    def select_subcategory(self, category):
        self.page.get_by_text(
            category, exact=True
        ).last.click()

    def navigate_to_machine_screws(self):

        self.open_menu()

        self.select_category("Fasteners")

        self.select_subcategory("Screws")

        self.page.get_by_text(
            "Machine Screws", exact=True
        ).last.click()
        