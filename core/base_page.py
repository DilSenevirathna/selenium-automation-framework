from urllib.parse import urljoin

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from core.config import Settings
from core.logger import get_logger

Locator = tuple[str, str]


class BasePage:
    """Thin wrapper over Selenium. Page objects inherit from this and never call
    the driver directly, so waiting and error handling live in one place."""

    path = "/"

    def __init__(self, driver: WebDriver, settings: Settings):
        self.driver = driver
        self.settings = settings
        self.log = get_logger(type(self).__name__)
        self._wait = WebDriverWait(
            driver,
            settings.timeout,
            poll_frequency=0.25,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    # navigation
    def open(self):
        url = urljoin(self.settings.base_url + "/", self.path.lstrip("/"))
        self.log.info("Open %s", url)
        self.driver.get(url)
        return self

    def wait_for_url(self, fragment: str) -> None:
        self._wait.until(EC.url_contains(fragment))

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    # element access
    def find(self, locator: Locator) -> WebElement:
        return self._wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator: Locator) -> list[WebElement]:
        return self._wait.until(EC.visibility_of_all_elements_located(locator))

    def is_visible(self, locator: Locator, timeout: float = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_absent(self, locator: Locator, timeout: float = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    # actions
    def click(self, locator: Locator) -> None:
        self.log.debug("Click %s", locator)
        element = self._wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            self.log.warning("Click intercepted on %s, using JS click", locator)
            self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator: Locator, text: str, clear: bool = True) -> None:
        element = self.find(locator)
        if clear:
            element.clear()
        if text:
            element.send_keys(text)

    def text_of(self, locator: Locator) -> str:
        return self.find(locator).text.strip()

    def texts_of(self, locator: Locator) -> list[str]:
        return [el.text.strip() for el in self.find_all(locator)]

    def select_by_value(self, locator: Locator, value: str) -> None:
        Select(self.find(locator)).select_by_value(value)
