import pytest
import logging
from playwright.sync_api import Page, expect

logging.basicConfig(level=logging.INFO)


@pytest.mark.parametrize("user,password,is_valid", [
    ("tomsmith", "SuperSecretPassword!", True),
    ("invalid_user", "SuperSecretPassword!", False),
    ("", "", False)
])
def test_login_matrix(page: Page, user: str, password: str, is_valid: bool):
    page.goto("https://herokuapp.com")
    logging.info(f"Testing login validation parameters for user: '{user}'")

    page.locator("#username").fill(user)
    page.locator("#password").fill(password)
    page.locator("button[type='submit']").click()

    if is_valid:
        expect(page.locator(".flash.success")).to_be_visible()
    else:
        page.screenshot(path=f"outputs/login_failure_{user}.png")
        expect(page.locator(".flash.error")).to_be_visible()
