from playwright.sync_api import Page
from Pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://practicetestautomation.com/practice-test-login/"
    
    USERNAME_INPUT = "#username"
    PASSWORD_INPUT = "#password"
    SUBMIT_BUTTON = "#submit"
    ERROR_MESSAGE = "#error"
    
    @classmethod
    def navigate_to_login(cls, page: Page):
        page.goto(cls.URL)
    
    @classmethod
    def enter_username(cls, page: Page, username: str):
        page.fill(cls.USERNAME_INPUT, username)
    
    @classmethod
    def enter_password(cls, page: Page, password: str):
        page.fill(cls.PASSWORD_INPUT, password)
    
    @classmethod
    def click_submit(cls, page: Page):
        page.click(cls.SUBMIT_BUTTON)
    
    @classmethod
    def get_error_message(cls, page: Page) -> str:
        return page.locator(cls.ERROR_MESSAGE).text_content()
    
    @classmethod
    def is_error_visible(cls, page: Page) -> bool:
        return page.locator(cls.ERROR_MESSAGE).is_visible()
    
    @classmethod
    def login(cls, page: Page, username: str, password: str):
        cls.enter_username(page, username)
        cls.enter_password(page, password)
        cls.click_submit(page)
