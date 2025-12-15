from playwright.sync_api import Page, expect


class InventoryPage:
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.inventory_container = page.locator("[data-test='inventory-container']")

    def is_opened(self):
        expect(self.page).to_have_url(self.URL)
        expect(self.inventory_container).to_be_visible()
