import pytest

from core.config import load_settings
from core.driver_factory import create_driver
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_json
from utils.screenshots import save_screenshot


def pytest_addoption(parser):
    group = parser.getgroup("framework")
    group.addoption("--browser", default=None, help="chrome | firefox | edge")
    group.addoption("--headless", action="store_true", default=None, help="run without UI")
    group.addoption("--base-url", default=None, help="override the application URL")
    group.addoption("--remote-url", default=None, help="Selenium Grid hub URL")


@pytest.fixture(scope="session")
def settings(request):
    return load_settings(
        browser=request.config.getoption("--browser"),
        headless=request.config.getoption("--headless"),
        base_url=request.config.getoption("--base-url"),
        remote_url=request.config.getoption("--remote-url"),
    )


@pytest.fixture(scope="session")
def users():
    return load_json("users.json")


@pytest.fixture
def driver(settings):
    drv = create_driver(settings)
    yield drv
    drv.quit()


@pytest.fixture
def login_page(driver, settings):
    return LoginPage(driver, settings).open()


@pytest.fixture
def inventory_page(driver, settings, login_page, users):
    """A browser that is already signed in and sitting on the product list."""
    login_page.login(**users["valid"])
    page = InventoryPage(driver, settings)
    assert page.is_loaded(), "Login did not land on the inventory page"
    return page


@pytest.fixture
def cart_page(driver, settings):
    return CartPage(driver, settings)


@pytest.fixture
def checkout_page(driver, settings):
    return CheckoutPage(driver, settings)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    drv = item.funcargs.get("driver")
    if drv is None:
        return

    save_screenshot(drv, item.name)
    html = item.config.pluginmanager.getplugin("html")
    if html:
        extras = getattr(report, "extras", [])
        extras.append(html.extras.png(drv.get_screenshot_as_base64(), "Failure screenshot"))
        extras.append(html.extras.url(drv.current_url, "Page at failure"))
        report.extras = extras
