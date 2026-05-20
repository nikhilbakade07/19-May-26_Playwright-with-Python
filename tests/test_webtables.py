from playwright.sync_api import Page


def test_web_table_operations(page: Page):
    page.goto("https://herokuapp.com")  # targeted sandbox structural equivalent
    # Dynamic Table validation patterns
    rows = page.locator("table tbody tr")
    row_count = rows.count()

    # Print all rows data
    for i in range(row_count):
        print(rows.nth(i).text_content())

    # Find specific item, validate data, perform action
    for i in range(row_count):
        row = rows.nth(i)
        if "Iuvaret0" in row.text_content():
            assert "$60.00" in row.text_content()  # Validate value
            row.locator("text=delete").click()  # Delete row action
            break
