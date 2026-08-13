import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from utils.excel_reader import read_excel_data

# Load dynamic test data from Excel
USER_TEST_DATA = read_excel_data("data/users_data.xlsx", "Sheet1")

@pytest.mark.datadriven
@pytest.mark.parametrize("user_data", USER_TEST_DATA)

def test_data_driven_login(page: Page, user_data: dict):
    login_page = LoginPage(page)

    # Extract row values
    username = user_data["username"]
    password = user_data["password"]
    expected_status = user_data["expected_status"]

    # Execute step
    login_page.navigate()
    login_page.login(username, password)

    # Validate against expected status from Excel file
    if expected_status == "success":
        assert page.url == "https://www.saucedemo.com/inventory.html", f"Login failed for valid user: {username}"
    elif expected_status == "locked_out":
        error_text = login_page.get_error_message()
        assert "Epic sadface: Sorry, this user has been locked out." in error_text
    elif expected_status == "invalid":
        error_text = login_page.get_error_message()
        assert "Epic sadface: Username and password do not match" in error_text