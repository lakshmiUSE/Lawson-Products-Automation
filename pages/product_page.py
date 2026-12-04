class ProductPage:

    def __init__(self, page):
        self.page = page

        self.heading = page.locator("h1")

        self.product_image = page.locator(
            'img[src*="product"], '
            '.product__media img'
        )

        self.price = page.locator(
            ".price, .product-price"
        )

        self.contact_pricing = page.get_by_text(
            "Contact for pricing", exact=False
        )

    def get_product_title(self):
        return self.heading.first.inner_text()

    def is_price_available(self):
        return (
            self.price.count() > 0
            or self.contact_pricing.count() > 0
        )