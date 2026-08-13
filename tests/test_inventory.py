import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_product_sorting(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    # Login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    # Test sorting Z to A
    inventory_page.sort_items("za")
    names_za = inventory_page.get_all_item_names()
    # Validate the list is actually sorted in reverse alphabetical order
    assert names_za == sorted(names_za, reverse=True), "Items are not sorted Z to A"

    # Test sorting Price Low to High
    inventory_page.sort_items("lohi")
    prices_lohi = inventory_page.get_all_item_prices()
    # Validate the numbers are ascending
    assert prices_lohi == sorted(prices_lohi), "Items are not sorted Low to High"


def test_cart_management(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)

    # Login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    # Add two items
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Bike Light")
    
    # Verify cart badge updates (we can check the DOM directly for the badge)
    assert page.locator(".shopping_cart_badge").inner_text() == "2"

    # Navigate to Cart
    inventory_page.navigate_to_cart()
    
    # Verify both items are in the cart
    cart_items = cart_page.get_cart_items()
    assert "Sauce Labs Backpack" in cart_items
    assert "Sauce Labs Bike Light" in cart_items

    # Remove an item from the cart
    cart_page.remove_item("Sauce Labs Backpack")
    updated_cart_items = cart_page.get_cart_items()
    assert "Sauce Labs Backpack" not in updated_cart_items
    
    # Continue shopping and verify URL changes back to inventory
    cart_page.click_continue_shopping()
    assert page.url == "https://www.saucedemo.com/inventory.html"