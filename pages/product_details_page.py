from pages.base_page import BasePage
from playwright.sync_api import Page

class ProductDetailsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.back_to_products_btn = "[data-test='back-to-products']"
        self.product_name = ".inventory_details_name"

    def get_product_name(self) -> str:
        return self.get_text(self.product_name)

    def click_back_to_products(self) -> None:
        self.click_element(self.back_to_products_btn)