from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetailsPage

def test_product_details(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    details_page = ProductDetailsPage(page)

    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    # Navigate to product details and verify
    inventory_page.click_product_name("Sauce Labs Fleece Jacket")
    assert details_page.get_product_name() == "Sauce Labs Fleece Jacket"
    
    # Go back to inventory
    details_page.click_back_to_products()
    assert page.url == "https://www.saucedemo.com/inventory.html"

def test_sidebar_and_footer(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    # Test Footer Links
    links = inventory_page.get_footer_links()
    assert "twitter.com/saucelabs" in links["twitter"]
    assert "facebook.com/saucelabs" in links["facebook"]
    assert "linkedin.com/" in links["linkedin"]

    # Test Reset App State (add item, reset, verify cart is empty)
    inventory_page.add_item_to_cart("Sauce Labs Onesie")
    assert page.locator(".shopping_cart_badge").is_visible()
    
    inventory_page.click_reset_app_state()
    # Playwright evaluates JS to check if element is gone from DOM
    assert not page.locator(".shopping_cart_badge").is_visible()

    # Test Logout
    inventory_page.click_logout()
    assert page.url == "https://www.saucedemo.com/"