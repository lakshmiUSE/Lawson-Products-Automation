
class ContentPage:

    def __init__(self, page):
        self.page = page

        self.announcement_links = page.locator(
            ".announcement-bar a"
        )

    def get_announcement_links(self):
        return self.announcement_links

    def click_announcement_link(self, link):
        link.click()

    def get_heading(self):
        return self.page.locator("h1").first
