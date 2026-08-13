from playwright.sync_api import Page, Locator

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str) -> None:
        """Navigates to the specified URL."""
        self.page.goto(url)

    def click_element(self, selector: str) -> None:
        """Waits for an element and clicks it."""
        self.page.locator(selector).click()

    def fill_text(self, selector: str, text: str) -> None:
        """Clears existing input and types text into a field."""
        locator = self.page.locator(selector)
        locator.fill("")
        locator.fill(text)

    def get_text(self, selector: str) -> str:
        """Returns inner text of an element."""
        return self.page.locator(selector).inner_text()

    def is_visible(self, selector: str) -> bool:
        """Checks if an element is visible on the page."""
        return self.page.locator(selector).is_visible()

    def open_sidebar(self) -> None:
        self.click_element("#react-burger-menu-btn")

    def close_sidebar(self) -> None:
        self.click_element("#react-burger-cross-btn")

    def click_logout(self) -> None:
        self.open_sidebar()
        self.click_element("#logout_sidebar_link")

    def click_reset_app_state(self) -> None:
        self.open_sidebar()
        self.click_element("#reset_sidebar_link")
        self.close_sidebar()  

    def get_footer_links(self) -> dict:
        """Returns the href attributes for the social media footer links."""
        return {
            "twitter": self.page.locator(".social_twitter a").get_attribute("href"),
            "facebook": self.page.locator(".social_facebook a").get_attribute("href"),
            "linkedin": self.page.locator(".social_linkedin a").get_attribute("href")
        }