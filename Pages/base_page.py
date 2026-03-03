from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page
    
    @classmethod
    def navigate(cls, page: Page, url: str):
        page.goto(url)
    
    @classmethod
    def get_title(cls, page: Page) -> str:
        return page.title()
    
    @classmethod
    def get_url(cls, page: Page) -> str:
        return page.url
    
    @classmethod
    def take_screenshot(cls, page: Page, filename: str):
        page.screenshot(path=f"Screenshots/{filename}")
