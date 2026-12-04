
from urllib.parse import urlparse
from pages.content_page import ContentPage


def test_announcement_links(page):
    page.goto("https://www.lawsonproducts.com")

    content = ContentPage(page)

    links = content.get_announcement_links()

    count = links.count()

    for i in range(count):
        link = links.nth(i)

        href = link.get_attribute("href")

        if not href:
            continue

        response = page.request.get(
            page.url.rstrip("/") + href
            if href.startswith("/")
            else href
        )

        assert response.status < 400, (
            f"Broken announcement link: {href}"
        )


from urllib.parse import urljoin, urlparse
import time


def test_footer_links(page):

    page.goto("https://www.lawsonproducts.com")

    footer_links = page.locator("footer a")

    count = footer_links.count()

    print(f"\nTotal footer links: {count}")

    failed_links = []

    for i in range(count):

        href = footer_links.nth(i).get_attribute("href")

        if not href:
            continue

        url = urljoin(page.url, href)

        if urlparse(url).netloc != "www.lawsonproducts.com":
            continue

        response = page.request.get(url)

        print(f"{url} - Status: {response.status}")

        if response.status == 429:
            print("Rate limited by website. Skipping this response.")
            continue

        if response.status >= 400:
            failed_links.append(
                f"{url} - Status: {response.status}"
            )

        time.sleep(1)

    assert not failed_links, (
        "Broken footer links:\n" + "\n".join(failed_links)
    )
