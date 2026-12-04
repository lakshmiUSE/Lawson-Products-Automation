from pages.home_page import HomePage


# US-1.1
def test_homepage_loads(page):

    home = HomePage(page)

    response = home.goto()

    assert response is not None
    assert response.status == 200

    assert "Lawson Products" in home.get_title()


# US-1.2

# US-1.2 Logo Visibility

def test_logo_visible(page):

    home = HomePage(page)

    home.goto()

    logo = page.locator(
        'header img[alt="Lawson Products"]'
    ).first

    assert logo.count() > 0, "Lawson logo not found"

    assert logo.is_visible(), "Lawson logo is not visible"



# US-1.3
def test_homepage_pom(page):

    home = HomePage(page)

    home.goto()

    assert home.logo.first.is_visible()