
import pytest
from playwright.sync_api import expect


def test_successful_login(login_page):
    login_page.login("standard_user", "secret_sauce")

    expect(login_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(login_page.page.locator(".title")).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (
            "standard_user",
            "wrong_password",
            "Epic sadface: Username and password do not match any user in this service"
        ),
        (
            "",
            "secret_sauce",
            "Epic sadface: Username is required"
        ),
        (
            "standard_user",
            "",
            "Epic sadface: Password is required"
        ),
        (
            "",
            "",
            "Epic sadface: Username is required"
        ),
        (
            "locked_out_user",
            "secret_sauce",
            "Epic sadface: Sorry, this user has been locked out."
        ),
        (
           "unknown_user",
           "secret_sauce",
           "Epic sadface: Username and password do not match any user in this service"
        ),
        (
           "STANDARD_USER",
           "secret_sauce",
           "Epic sadface: Username and password do not match any user in this service"
        ),

    ],
    ids=[
        "invalid_password",
        "empty_username",
        "empty_password",
        "empty_credentials",
        "locked_user",
        "unknown_user",
        "uppercase_username"
    ]
)
def test_invalid_login(login_page, username, password, expected_error):
    login_page.login(username, password)

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_have_text(expected_error)


