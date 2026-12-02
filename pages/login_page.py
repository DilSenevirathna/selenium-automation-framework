from selenium.webdriver.common.by import By

from core.base_page import BasePage


class LoginPage(BasePage):
    path = "/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def login(self, username: str, password: str):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
        return self

    def error_message(self) -> str:
        return self.text_of(self.ERROR)

    def is_loaded(self) -> bool:
        return self.is_visible(self.SUBMIT)
