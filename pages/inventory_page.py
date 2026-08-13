from pages.base_page import BasePage
from playwright.sync_api import Page

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_icon = ".shopping_cart_link"
        self.sort_dropdown = "[data-test='product-sort-container']"
        self.inventory_item_names = ".inventory_item_name"
        self.inventory_item_prices = ".inventory_item_price"

    def add_item_to_cart(self, item_name: str) -> None:
        """
        Clicks the 'Add to cart' button for a specific item.
        Swag Labs formats buttons dynamically, e.g., 'add-to-cart-sauce-labs-backpack'
        """
        formatted_name = item_name.lower().replace(" ", "-")
        selector = f"[data-test='add-to-cart-{formatted_name}']"
        self.page.click(selector)

    def remove_item(self, item_name: str) -> None:
        """Clicks the 'Remove' button for a specific item."""
        formatted_name = item_name.lower().replace(" ", "-")
        selector = f"[data-test='remove-{formatted_name}']"
        self.click_element(selector)

    def navigate_to_cart(self) -> None:
        """
        Clicks the cart icon to navigate to the cart page.
        """
        self.page.click(self.cart_icon)

    def sort_items(self, sort_value: str) -> None:
        """Sorts items by value: 'az', 'za', 'lohi', 'hilo'"""
        self.page.locator(self.sort_dropdown).select_option(sort_value)

    def get_all_item_names(self) -> list:
        """Returns a list of all product names currently displayed."""
        return self.page.locator(self.inventory_item_names).all_inner_texts()

    def get_all_item_prices(self) -> list:
        """Returns a list of all product prices as floats for numerical comparison."""
        prices = self.page.locator(self.inventory_item_prices).all_inner_texts()
        return [float(price.replace('$', '')) for price in prices]

    def click_product_name(self, item_name: str) -> None:
        """Clicks on a product name to open its details page."""
        self.page.locator(".inventory_item_name", has_text=item_name).click()