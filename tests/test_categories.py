import json

from config.config import BASE_URL


# US-2.3
def test_categories(page):

    with open(
        "test_data/categories.json", "r"
    ) as file:

        categories = json.load(file)

    for item in categories:

        category = item["category"]
        url = item["url"]

        print("Category:", category)

        response = page.goto(BASE_URL + url)

        assert response is not None

        assert response.status == 200

        assert page.locator("h1").first.is_visible()

        heading = page.locator("h1").first.inner_text()

        assert heading.strip() != ""