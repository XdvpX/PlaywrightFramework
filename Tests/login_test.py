import pytest
from playwright.sync_api import Page
from Pages.login_page import LoginPage
from Pages.home_page import HomePage


@pytest.mark.case_id("TC001")
def test_positive_login(page: Page, login_credentials):
    """
    Verify successful login with valid credentials
    """
    LoginPage.navigate_to_login(page)
    LoginPage.login(page, login_credentials["valid_username"], login_credentials["valid_password"])
    
    assert HomePage.is_logged_in(page)
    assert "Logged In Successfully" in HomePage.get_page_title(page)
    assert HomePage.is_logout_button_visible(page)


@pytest.mark.case_id("TC002")
def test_negative_username(page: Page, login_credentials):
    """
    Verify error message with invalid username
    """
    LoginPage.navigate_to_login(page)
    LoginPage.login(page, login_credentials["invalid_username"], login_credentials["valid_password"])
    
    assert LoginPage.is_error_visible(page)
    assert LoginPage.get_error_message(page) == "Your username is invalid!"


@pytest.mark.case_id("TC003")
def test_negative_password(page: Page, login_credentials):
    """
    Verify error message with invalid password
    """
    LoginPage.navigate_to_login(page)
    LoginPage.login(page, login_credentials["valid_username"], login_credentials["invalid_password"])
    
    assert LoginPage.is_error_visible(page)
    assert LoginPage.get_error_message(page) == "Your password is invalid!"


@pytest.mark.case_id("TC004")
def test_empty_credentials(page: Page):
    """
    Verify behavior with empty form submission
    """
    LoginPage.navigate_to_login(page)
    LoginPage.click_submit(page)
    
    assert page.url == LoginPage.URL
