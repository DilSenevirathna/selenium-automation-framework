from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver

from core.config import Settings
from core.logger import get_logger

log = get_logger("driver")


def _chrome_options(s: Settings) -> ChromeOptions:
    opts = ChromeOptions()
    if s.headless:
        opts.add_argument("--headless=new")
    opts.add_argument(f"--window-size={s.window_size.replace('x', ',')}")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-notifications")
    # keep the browser's password prompts out of the way
    opts.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    return opts


def _firefox_options(s: Settings) -> FirefoxOptions:
    opts = FirefoxOptions()
    if s.headless:
        opts.add_argument("-headless")
    return opts


def _edge_options(s: Settings) -> EdgeOptions:
    opts = EdgeOptions()
    if s.headless:
        opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    return opts


_BROWSERS = {
    "chrome": (_chrome_options, webdriver.Chrome),
    "firefox": (_firefox_options, webdriver.Firefox),
    "edge": (_edge_options, webdriver.Edge),
}


def create_driver(settings: Settings) -> WebDriver:
    if settings.browser not in _BROWSERS:
        raise ValueError(
            f"Unsupported browser '{settings.browser}'. Choose from: {', '.join(_BROWSERS)}"
        )

    build_options, local_driver = _BROWSERS[settings.browser]
    options = build_options(settings)

    if settings.remote_url:
        log.info("Starting %s on grid %s", settings.browser, settings.remote_url)
        driver = webdriver.Remote(command_executor=settings.remote_url, options=options)
    else:
        log.info("Starting local %s (headless=%s)", settings.browser, settings.headless)
        driver = local_driver(options=options)

    width, height = (int(x) for x in settings.window_size.lower().split("x"))
    driver.set_window_size(width, height)
    driver.set_page_load_timeout(settings.page_load_timeout)
    return driver
