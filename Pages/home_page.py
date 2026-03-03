from playwright.sync_api import Page
from Pages.base_page import BasePage


class HomePage(BasePage):
    SUCCESS_URL = "https://practicetestautomation.com/logged-in-successfully/"
    
    PAGE_TITLE = ".post-title"
    LOGOUT_BUTTON = "text=Log out"
    SUCCESS_MESSAGE = ".post-content"
    
    @classmethod
    def is_logged_in(cls, page: Page) -> bool:
        return cls.SUCCESS_URL in page.url
    
    @classmethod
    def get_page_title(cls, page: Page) -> str:
        return page.locator(cls.PAGE_TITLE).text_content()
    
    @classmethod
    def is_logout_button_visible(cls, page: Page) -> bool:
        return page.locator(cls.LOGOUT_BUTTON).is_visible()
    
    @classmethod
    def click_logout(cls, page: Page):
        page.click(cls.LOGOUT_BUTTON)
    
    @classmethod
    def get_success_message(cls, page: Page) -> str:
        return page.locator(cls.SUCCESS_MESSAGE).text_content()
