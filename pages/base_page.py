from playwright.sync_api import Page


class BasePage:
    """Shared navigation and helper actions for all Page Objects."""

    def __init__(self, page: Page, base_url: str = "https://www.saucedemo.com") -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path: str = "/") -> None:
        self.page.goto(f"{self.base_url}{path}", wait_until="domcontentloaded")
