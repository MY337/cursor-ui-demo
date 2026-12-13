import re

from playwright.sync_api import Locator, Page


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        # Inventory header is a span.title ("Products"), not document.title ("Swag Labs").
        self.page_title = page.get_by_text("Products", exact=True)
        self.cart_button = page.get_by_role("button", name=re.compile(r"^Cart"))

    def product_card(self, product_name: str) -> Locator:
        return self.page.locator("div.inventory_item").filter(
            has=self.page.get_by_text(product_name, exact=True)
        )

    def add_to_cart_button(self, product_name: str) -> Locator:
        return self.product_card(product_name).get_by_role("button", name="Add to cart")

    def cart_badge(self) -> Locator:
        return self.cart_button.get_by_text(re.compile(r"^\d+$"))

    def add_product_to_cart(self, product_name: str) -> None:
        self.add_to_cart_button(product_name).click()
