from pages.base_page import BasePage
from playwright.sync_api import Page

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_icon = ".shopping_cart_link"

    def add_item_to_cart(self, item_name: str) -> None:
        """
        Clicks the 'Add to cart' button for a specific item.
        Swag Labs formats buttons dynamically, e.g., 'add-to-cart-sauce-labs-backpack'
        """
        formatted_name = item_name.lower().replace(" ", "-")
        selector = f"[data-test='add-to-cart-{formatted_name}']"
        self.page.click(selector)

    def navigate_to_cart(self) -> None:
        """
        Clicks the cart icon to navigate to the cart page.
        """
        self.page.click(self.cart_icon)