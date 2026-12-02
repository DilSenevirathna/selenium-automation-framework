from selenium.webdriver.common.by import By

from core.base_page import BasePage


class CartPage(BasePage):
    path = "/cart.html"

    ITEM_NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def item_names(self) -> list[str]:
        if not self.is_visible(self.ITEM_NAMES, timeout=2):
            return []
        return self.texts_of(self.ITEM_NAMES)

    def checkout(self):
        self.click(self.CHECKOUT)
        self.wait_for_url("/checkout-step-one.html")
