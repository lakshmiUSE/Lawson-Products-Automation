# US-3.1 Product Cards
def test_product_cards(page):

    page.goto("https://www.lawsonproducts.com/collections/nuts-wf45")

    products = page.locator('a[href*="/products/"]')

    assert products.count() > 0

    assert products.first.is_visible()


# US-3.2 Apply Filter
def test_filter_products(page):

    page.goto("https://www.lawsonproducts.com/collections/nuts-wf45")

    filters = page.locator('input[type="checkbox"]')

    assert filters.count() > 0

    filters.first.check()

    assert filters.first.is_checked()


# US-3.3 Sort Products


def test_sort_products(page):

    page.goto("https://www.lawsonproducts.com/collections/nuts-wf45")

    sort = page.locator("select").first

    assert sort.is_visible(), "Sort dropdown is not visible"

    sort.select_option(label="Most popular")

    assert sort.input_value() != "", "Sorting option not selected"

    print("Selected sorting:", sort.locator("option:checked").text_content())



# US-3.4 Pagination
def test_pagination(page):

    page.goto("https://www.lawsonproducts.com/collections/nuts-wf45")

    page.wait_for_load_state("domcontentloaded")

    print("Current URL:", page.url)

    links = page.locator("a")

    for i in range(links.count()):
        link = links.nth(i)

        text = link.inner_text().strip()
        href = link.get_attribute("href")

        if "next" in text.lower() or "page=" in str(href):
            print("Text:", text, "Href:", href)

    print("Rel next count:", page.locator('a[rel="next"]').count())



# US-3.5 Product Details
def test_product_details(page):

    page.goto("https://www.lawsonproducts.com/collections/nuts-wf45")

    product = page.locator('a[href*="/products/"]').first

    assert product.is_visible()

    product.click()

    page.wait_for_load_state("domcontentloaded")

    assert "/products/" in page.url

    assert page.locator("h1").first.is_visible()

    assert page.locator("main img").count() > 0