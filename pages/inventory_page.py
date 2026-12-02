import re

from selenium.webdriver.common.by import By

from core.base_page import BasePage


def _slug(product_name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", product_name.lower()).strip("-")


class InventoryPage(BasePage):
    path = "/inventory.html"

    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    def is_loaded(self) -> bool:
        return self.is_visible(self.TITLE) and self.text_of(self.TITLE) == "Products"

    def product_names(self) -> list[str]:
        return self.texts_of(self.NAMES)

    def product_prices(self) -> list[float]:
        return [float(t.replace("$", "")) for t in self.texts_of(self.PRICES)]

    def sort_by(self, value: str):
        """value is one of: az, za, lohi, hilo"""
        self.select_by_value(self.SORT, value)
        return self

    def add_to_cart(self, product_name: str):
        self.click((By.CSS_SELECTOR, f"[data-test='add-to-cart-{_slug(product_name)}']"))
        return self

    def remove_from_cart(self, product_name: str):
        self.click((By.CSS_SELECTOR, f"[data-test='remove-{_slug(product_name)}']"))
        return self

    def cart_count(self) -> int:
        if not self.is_visible(self.CART_BADGE, timeout=1):
            return 0
        return int(self.text_of(self.CART_BADGE))

    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url("/cart.html")

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT)
