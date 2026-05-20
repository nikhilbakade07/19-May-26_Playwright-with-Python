from playwright.sync_api import sync_playwright


def test_wait_mechanisms():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Concept check: Implicit wait is handled natively by Playwright auto-waiting.
        page.goto("https://herokuapp.com")

        # Explicit wait actions
        page.locator("button").click()

        # wait_for_selector
        page.wait_for_selector("#finish", state="visible", timeout=10000)

        # wait_for_load_state
        page.goto("https://herokuapp.com")
        page.wait_for_load_state("domcontentloaded")

        # network idle wait
        page.goto("https://herokuapp.com", wait_until="networkidle")

        print("Wait mechanisms passed successfully")
        browser.close()
