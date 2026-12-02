from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class InventoryPage(BasePage):
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def is_loaded(self) -> bool:
        return self.find_visible(self.INVENTORY_LIST).is_displayed()

    def sort_by(self, value: str) -> None:
        dropdown = Select(self.find_visible(self.SORT_DROPDOWN))
        dropdown.select_by_value(value)

    def get_item_prices(self) -> list[float]:
        self.find_visible(self.ITEM_PRICES)
        elements = self.driver.find_elements(*self.ITEM_PRICES)
        return [float(el.text.replace("$", "").strip()) for el in elements]

    def add_item_to_cart(self, item_slug: str) -> None:
        self.click((By.ID, f"add-to-cart-{item_slug}"))

    def get_cart_count(self) -> int:
        return int(self.get_text(self.CART_BADGE))

    def open_cart(self) -> None:
        self.click(self.CART_LINK)
