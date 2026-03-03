from datetime import datetime
from playwright.sync_api import Page


class Helpers:
    
    @staticmethod
    def generate_timestamp():
        return datetime.now().strftime("%Y%m%d_%H%M%S")
    
    @staticmethod
    def take_screenshot(page: Page, name: str):
        timestamp = Helpers.generate_timestamp()
        filename = f"Screenshots/{name}_{timestamp}.png"
        page.screenshot(path=filename)
        return filename
    
    @staticmethod
    def wait_for_element(page: Page, selector: str, timeout: int = 5000):
        page.wait_for_selector(selector, timeout=timeout)
    
    @staticmethod
    def get_element_text(page: Page, selector: str) -> str:
        return page.locator(selector).text_content()
    
    @staticmethod
    def is_element_visible(page: Page, selector: str) -> bool:
        return page.locator(selector).is_visible()
