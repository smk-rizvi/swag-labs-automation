from pages.base_page import BasePage
from playwright.sync_api import Page

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = "#user-name"
        self.password_input = "#password"
        self.login_button = "#login-button"
        self.error_message_box = "[data-test='error']"

    def navigate(self) -> None:
        """Opens the Swag Labs login page."""
        self.navigate_to("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """Performs login action with provided credentials."""
        self.fill_text(self.username_input, username)
        self.fill_text(self.password_input, password)
        self.click_element(self.login_button)

    def get_error_message(self) -> str:
        """Retrieves text from the error banner on failed login."""
        return self.get_text(self.error_message_box)
        