from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    assert inventory_page.is_loaded()


def test_invalid_login_shows_error(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "wrong_password")

    assert "do not match" in login_page.get_error_message().lower()


def test_locked_out_user_shows_error(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    assert "locked out" in login_page.get_error_message().lower()


def test_sort_products_price_low_to_high(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.sort_by("lohi")

    prices = inventory_page.get_item_prices()
    assert len(prices) > 0
    assert prices == sorted(prices)


def test_add_items_updates_cart_badge(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.add_item_to_cart("sauce-labs-bike-light")

    assert inventory_page.get_cart_count() == 2
