import allure
from playwright.sync_api import expect

from config import PRODUCT_NAME
from pages.inventory_page import InventoryPage


@allure.feature("购物车")
@allure.story("添加商品到购物车")
def test_add_first_product_to_cart(logged_in_inventory: InventoryPage) -> None:
    logged_in_inventory.add_product_to_cart(PRODUCT_NAME)

    expect(logged_in_inventory.cart_badge()).to_have_text("1")
    expect(logged_in_inventory.add_to_cart_button(PRODUCT_NAME)).to_have_count(0)
    expect(
        logged_in_inventory.product_card(PRODUCT_NAME).get_by_role("button", name="Remove")
    ).to_be_visible()
