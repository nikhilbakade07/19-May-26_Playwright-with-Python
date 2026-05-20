from playwright.sync_api import sync_playwright


def run_multi_browser_test():
    with sync_playwright() as p:
        for browser_type in [p.chromium, p.firefox]:
            # Incognito context
            browser = browser_type.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()
            page.goto("https://herokuapp.com")

            # Handle popup/multi-tabs
            with context.expect_page() as new_page_info:
                page.locator("text=Click Here").click()
            new_tab = new_page_info.value

            new_tab.bring_to_front()
            print(f"Tab Title: {new_tab.title()} on browser {browser_type.name}")
            new_tab.close()
            browser.close()


if __name__ == "__main__":
    run_multi_browser_test()
