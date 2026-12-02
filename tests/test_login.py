import pytest

from pages.inventory_page import InventoryPage
from utils.data_loader import load_json

INVALID = load_json("users.json")["invalid_logins"]


@pytest.mark.smoke
def test_valid_user_reaches_inventory(login_page, driver, settings, users):
    login_page.login(**users["valid"])

    inventory = InventoryPage(driver, settings)
    assert inventory.is_loaded()
    assert "/inventory.html" in inventory.current_url


@pytest.mark.negative
@pytest.mark.parametrize("case", INVALID, ids=[c["id"] for c in INVALID])
def test_invalid_credentials_show_error(login_page, case):
    login_page.login(case["username"], case["password"])

    assert case["error"] in login_page.error_message()
    assert login_page.is_loaded()


@pytest.mark.negative
def test_locked_out_user_is_rejected(login_page, users):
    login_page.login(**users["locked"])

    assert users["locked_error"] in login_page.error_message()


@pytest.mark.regression
def test_logout_returns_to_login(inventory_page, login_page):
    inventory_page.logout()

    assert login_page.is_loaded()
