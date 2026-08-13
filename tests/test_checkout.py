import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from utils.excel_reader import read_excel_data

# Load dynamic checkout data
CHECKOUT_TEST_DATA = read_excel_data("data/checkout_data.xlsx", "Sheet1")

@pytest.mark.datadriven
@pytest.mark.parametrize("checkout_data", CHECKOUT_TEST_DATA)
def test_data_driven_checkout(page: Page, checkout_data: dict):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    # 1. Log in with valid credentials
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    # 2. Add an item and go to checkout
    inventory_page.add_item_to_cart("sauce labs backpack")
    inventory_page.navigate_to_cart()
    checkout_page.click_checkout()

    # 3. Fill the form with Excel data
    checkout_page.fill_checkout_info(
        checkout_data.get("first_name", ""),
        checkout_data.get("last_name", ""),
        checkout_data.get("postal_code", "")
    )

    # 4. Assert based on expected status
    if checkout_data["expected_status"] == "success":
        # If successful, finish the order and verify completion
        checkout_page.finish_order()
        assert checkout_page.get_completion_text() == "Thank you for your order!"
    else:
        # If expected to fail, verify the exact error message matches Excel
        actual_error = checkout_page.get_error_message()
        assert checkout_data["expected_error"] in actual_error

