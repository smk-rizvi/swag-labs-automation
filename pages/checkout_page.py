from pages.base_page import BasePage
from playwright.sync_api import Page

class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        # Selectors
        self.checkout_button = "[data-test='checkout']"
        self.first_name_input = "[data-test='firstName']"
        self.last_name_input = "[data-test='lastName']"
        self.postal_code_input = "[data-test='postalCode']"
        self.continue_button = "[data-test='continue']"
        self.finish_button = "[data-test='finish']"
        self.error_message = "[data-test='error']"
        self.complete_header = ".complete-header"

    def click_checkout(self) -> None:
        self.page.click(self.checkout_button)

    def fill_checkout_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        # We use 'or ""' to ensure None values from Excel are typed as empty strings
        self.fill_text(self.first_name_input, first_name or "")
        self.fill_text(self.last_name_input, last_name or "")
        self.fill_text(self.postal_code_input, postal_code or "")
        self.click_element(self.continue_button)

    def finish_order(self) -> None:
        self.click_element(self.finish_button)

    def get_error_message(self) -> str:
        return self.get_text(self.error_message)

    def get_completion_text(self) -> str:
        return self.get_text(self.complete_header)