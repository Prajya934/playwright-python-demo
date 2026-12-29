from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object for product listing, sorting, and cart actions."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title: Locator = page.locator('[data-test="title"]')
        self.sort_select: Locator = page.locator('[data-test="product-sort-container"]')
        self.item_prices: Locator = page.locator('[data-test="inventory-item-price"]')
        self.cart_badge: Locator = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link: Locator = page.locator('[data-test="shopping-cart-link"]')

    def sort_by(self, value: str) -> None:
        self.sort_select.select_option(value)

    def get_prices(self) -> list[float]:
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "").strip()) for price in raw_prices]

    def add_item_to_cart(self, item_slug: str) -> None:
        self.page.locator(f'[data-test="add-to-cart-{item_slug}"]').click()

    def remove_item_from_cart(self, item_slug: str) -> None:
        self.page.locator(f'[data-test="remove-{item_slug}"]').click()

    def open_cart(self) -> None:
        self.cart_link.click()
