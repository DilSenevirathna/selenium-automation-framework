import re

from selenium.webdriver.common.by import By

from core.base_page import BasePage

_MONEY = re.compile(r"\$(\d+(?:\.\d{2})?)")


def _amount(label: str) -> float:
    match = _MONEY.search(label)
    if not match:
        raise ValueError(f"No amount found in '{label}'")
    return float(match.group(1))


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    SUBTOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    CONFIRMATION = (By.CSS_SELECTOR, ".complete-header")

    def fill_details(self, first: str, last: str, postal: str):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        return self

    def continue_to_overview(self):
        self.click(self.CONTINUE)

    def error_message(self) -> str:
        return self.text_of(self.ERROR)

    def subtotal(self) -> float:
        return _amount(self.text_of(self.SUBTOTAL))

    def tax(self) -> float:
        return _amount(self.text_of(self.TAX))

    def total(self) -> float:
        return _amount(self.text_of(self.TOTAL))

    def finish(self) -> str:
        self.click(self.FINISH)
        return self.text_of(self.CONFIRMATION)
