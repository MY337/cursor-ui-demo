import re

import allure
from playwright.sync_api import expect

from config import PASSWORD, USERNAME
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@allure.feature("登录")
@allure.story("登录成功")
def test_login_success(login_page: LoginPage, inventory_page: InventoryPage) -> None:
    login_page.open()
    login_page.login(USERNAME, PASSWORD)

    expect(login_page.page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(inventory_page.page_title).to_be_visible()
    expect(inventory_page.page_title).to_contain_text("Products")
