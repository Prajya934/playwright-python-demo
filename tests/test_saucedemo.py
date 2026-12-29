import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
DEMO_PASSWORD = "secret_sauce"


@pytest.mark.smoke
def test_valid_login_opens_inventory(page: Page) -> None:
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(STANDARD_USER, DEMO_PASSWORD)

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(inventory.title).to_have_text("Products")


@pytest.mark.smoke
def test_locked_out_user_shows_error(page: Page) -> None:
    login = LoginPage(page)

    login.load()
    login.login(LOCKED_OUT_USER, DEMO_PASSWORD)

    expect(login.error_banner).to_be_visible()
    expect(login.error_banner).to_contain_text("locked out")


@pytest.mark.regression
def test_invalid_credentials_rejected(page: Page) -> None:
    login = LoginPage(page)

    login.load()
    login.login("invalid_user", "wrong_password")

    expect(login.error_banner).to_be_visible()
    expect(login.error_banner).to_contain_text("do not match")


@pytest.mark.regression
def test_price_sort_low_to_high(page: Page) -> None:
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(STANDARD_USER, DEMO_PASSWORD)
    inventory.sort_by("lohi")

    prices = inventory.get_prices()
    assert prices == sorted(prices), f"Prices are not sorted ascending: {prices}"


@pytest.mark.regression
def test_add_and_remove_cart_updates_badge(page: Page) -> None:
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(STANDARD_USER, DEMO_PASSWORD)

    inventory.add_item_to_cart("sauce-labs-backpack")
    inventory.add_item_to_cart("sauce-labs-bike-light")
    expect(inventory.cart_badge).to_have_text("2")

    inventory.remove_item_from_cart("sauce-labs-bike-light")
    expect(inventory.cart_badge).to_have_text("1")


@pytest.mark.regression
def test_cart_page_shows_added_item(page: Page) -> None:
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.load()
    login.login(STANDARD_USER, DEMO_PASSWORD)

    inventory.add_item_to_cart("sauce-labs-backpack")
    inventory.open_cart()

    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(page.locator('[data-test="cart-list"] [data-test="inventory-item-name"]')).to_have_text("Sauce Labs Backpack")
