

# US-2.1 Main Categories Visible

import json

from pages.home_page import HomePage
from pages.navigation_page import NavigationPage


# US-2.1 - Main Categories Visibility
def test_main_categories_visible(page):

    home = HomePage(page)
    home.goto()

    navigation = NavigationPage(page)
    navigation.open_menu()

    with open("test_data/main_categories.json", "r") as file:
        data = json.load(file)

    for category in data["main_categories"]:

        category_locator = page.get_by_text(
            category, exact=True
        ).first

        category_locator.wait_for(
            state="visible",
            timeout=10000
        )

        assert category_locator.is_visible(), (
            f"{category} category is not visible"
        )


# US-2.2 - Machine Screws Navigation
def test_machine_screws_navigation(page):

    home = HomePage(page)
    home.goto()

    navigation = NavigationPage(page)
    navigation.open_menu()

    fasteners = page.get_by_text("Fasteners", exact=True)

    print("Fasteners count:", fasteners.count())

    for i in range(fasteners.count()):
        item = fasteners.nth(i)
        print("Fasteners:", i, item.is_visible(), item.bounding_box())

    # Continue after identifying the correct menu element





# US-2.4 - Safety Shop All
def test_safety_shop_all(page):

    page.goto("https://www.lawsonproducts.com")

    safety = page.get_by_text("Safety", exact=True)

    print("Safety count:", safety.count())

    for i in range(safety.count()):
        item = safety.nth(i)
        print("Safety:", i, item.is_visible(), item.bounding_box())
