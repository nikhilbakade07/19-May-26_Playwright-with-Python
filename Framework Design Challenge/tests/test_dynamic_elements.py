from playwright.sync_api import Page, expect


def test_dynamic_interactions(page: Page):
    page.goto("https://the-internet.herokuapp.com/")

    # Hover menu actions
    page.locator(".figure").first.hover()
    expect(page.locator("text=view profile").first).to_be_visible()

    # Drag and Drop profile
    page.goto("https://the-internet.herokuapp.com/")
    page.drag_and_drop("#column-a", "#column-b")
    expect(page.locator("#column-a >> header")).to_have_text("B")
