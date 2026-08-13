from pages.base_page import BasePage
from playwright.sync_api import Page

class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.continue_shopping_button = "[data-test='continue-shopping']"
        self.checkout_button = "[data-test='checkout']"
        self.cart_item_names = ".inventory_item_name"

    def remove_item(self, item_name: str) -> None:
        """Removes an item directly from the cart screen."""
        formatted_name = item_name.lower().replace(" ", "-")
        selector = f"[data-test='remove-{formatted_name}']"
        self.click_element(selector)

    def click_continue_shopping(self) -> None:
        self.click_element(self.continue_shopping_button)

    def get_cart_items(self) -> list:
        """Returns a list of item names currently inside the cart."""
        return self.page.locator(self.cart_item_names).all_inner_texts()