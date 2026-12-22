
from playwright.sync_api import expect


def test_successful_login(login_page):
    login_page.login("standard_user", "secret_sauce")

    expect(login_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(login_page.page.locator(".title")).to_have_text("Products")


def test_invalid_password(login_page):
    login_page.login("standard_user", "wrong_password")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_empty_username(login_page):
    login_page.login("", "secret_sauce")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Username is required"
    )


def test_empty_password(login_page):
    login_page.login("standard_user", "")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Password is required"
    )


def test_empty_credentials(login_page):
    login_page.login("", "")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Username is required"
    )


def test_locked_user(login_page):
    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_have_text(
        "Epic sadface: Sorry, this user has been locked out."
    )

