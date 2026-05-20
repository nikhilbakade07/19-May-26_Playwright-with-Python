from playwright.sync_api import sync_playwright


def test_locators():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://herokuapp.com")

        # Locators
        page.locator("id=username").fill("tomsmith")  # ID
        page.locator(".radius").first.click()  # Class
        page.locator("text=Login Page")  # Text
        page.locator("//input[@id='password']").fill("SuperSecretPassword!")  # XPath
        page.locator("button[type='submit']").click()  # CSS
        page.locator("button").nth(0)  # Nth element
        page.locator("form#login >> button[type='submit']").click()  # Parent-child

        print("Element located successfully")
        browser.close()


if __name__ == "__main__":
    test_locators()
