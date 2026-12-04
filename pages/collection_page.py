class CollectionPage:

    def __init__(self, page):
        self.page = page

        self.heading = page.locator("h1")

        self.product_cards = page.locator(
            ".product-card, .product-grid-item, "
            "li.grid__item"
        )

        self.product_links = page.locator(
            'a[href*="/products/"]'
        )

        self.filter_button = page.get_by_text(
            "Show Filters", exact=True
        )

        self.sort_dropdown = page.locator(
            'select[name="sort_by"]'
        )

        self.next_button = page.get_by_role(
            "link", name="Next"
        )

    def get_heading(self):
        return self.heading.first.inner_text()

    def get_product_count(self):
        return self.product_links.count()

    def open_first_product(self):
        self.product_links.first.click()

    def select_sort(self, value):
        self.sort_dropdown.select_option(label=value)