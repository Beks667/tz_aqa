import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@allure.feature("Login")
@allure.story("Successful login")
def test_success_login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(page)
    inventory_page.is_opened()


@allure.feature("Login")
@allure.story("Wrong password")
def test_login_with_wrong_password(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "wrong_password")

    assert login_page.get_error_text()
    assert "Epic sadface" in login_page.get_error_text()


@allure.feature("Login")
@allure.story("Locked out user")
def test_login_locked_out_user(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    error_text = login_page.get_error_text()
    assert error_text
    assert "locked out" in error_text.lower()


@allure.feature("Login")
@allure.story("Empty fields")
def test_login_with_empty_fields(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "")

    error_text = login_page.get_error_text()
    assert error_text
    assert "Username is required" in error_text or "Epic sadface" in error_text


@allure.feature("Login")
@allure.story("Performance glitch user")
def test_login_performance_glitch_user(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("performance_glitch_user", "secret_sauce")

    inventory_page = InventoryPage(page)
    inventory_page.is_opened()
