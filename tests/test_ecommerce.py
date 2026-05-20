from playwright.sync_api import Page, expect


def test_ecommerce_workflow(page: Page):
    # Setup mock / navigation target demo
    page.goto("https://demoblaze.com")

    # Search / Select Product
    page.locator("text=Samsung galaxy s6").click()
    expect(page.locator(".name")).to_have_text("Samsung galaxy s6")
    expect(page.locator(".price-container")).to_contain_text("$360")

    # Add to cart
    page.on("dialog", lambda dialog: dialog.accept())
    page.locator("text=Add to cart").click()

    # Cart Validations
    page.locator("#cartur").click()
    expect(page.locator("td:nth-child(2)")).to_contain_text("Samsung galaxy s6")
    expect(page.locator("#totalp")).to_have_text("360")

    # Checkout
    page.locator("button[data-target='#orderModal']").click()
    page.locator("#name").fill("John Doe")
    page.locator("#card").fill("123456789")
    page.locator("button[onclick='purchaseOrder()']").click()

    expect(page.locator(".sweet-alert >> h2")).to_have_text("Thank you for your purchase!")
