# US-2.5
def test_homepage_metadata(page):

    page.goto("https://www.lawsonproducts.com")

    title = page.title()

    description = page.locator(
        'meta[name="description"]'
    ).get_attribute("content")

    assert "Industrial Supplies" in title
    assert "Lawson Products" in title

    assert description is not None

    description = description.lower()

    assert any(
        word in description
        for word in ["fasteners", "chemicals", "safety"]
    )