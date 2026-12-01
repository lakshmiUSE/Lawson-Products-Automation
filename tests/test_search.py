
import pytest
from playwright.sync_api import expect

from pages.search_page import SearchPage


# US-4.1 Search by keyword
def test_search_by_keyword(page):

    page.goto("https://www.lawsonproducts.com")

    search = SearchPage(page)

    search.search_product("hex bolts")

    search.products.first.wait_for(state="visible")

    product_titles = search.products.all_text_contents()

    ("Product Titles:", product_titles)

    assert any(
        "bolt" in title.lower()
        for title in product_titles
    ), "No product title contains bolt"


# US-4.2 Search by part number
def test_search_by_part_number(page):

    page.goto("https://www.lawsonproducts.com")

    search = SearchPage(page)

    search.search_product("ENTER_VALID_SKU")

    expect(search.products.first).to_be_visible()


# US-4.3 Search with no results
def test_search_no_results(page):

    page.goto("https://www.lawsonproducts.com")

    search = SearchPage(page)

    search.search_product("zzzzqqqq12345")

    message = page.get_by_text(
        "We didn't find any results.",
        exact=False
    )

    expect(message).to_be_visible()

    expect(search.products).to_have_count(0)
    


# US-4.4 Search suggestions
def test_search_suggestions(page):

    page.goto("https://www.lawsonproducts.com")

    search = SearchPage(page)

    search.search_box.fill("glov")

    suggestions = page.locator(
        "[role='option']"
    )

    expect(suggestions.first).to_be_visible(timeout=5000)


# US-4.5 Parameterized search
@pytest.mark.parametrize("keyword", [
    "drill bits",
    "safety glasses",
    "hydraulic hose",
    "cable ties"
])
def test_parameterized_search(page, keyword):

    page.goto("https://www.lawsonproducts.com")

    search = SearchPage(page)

    search.search_product(keyword)

    expect(search.products.first).to_be_visible(timeout=10000)
