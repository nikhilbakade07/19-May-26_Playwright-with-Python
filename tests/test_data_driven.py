import json
import csv
from playwright.sync_api import Page, expect

def get_csv_data():
    with open("data/users.csv", mode="r") as file:
        return list(csv.DictReader(file))

def test_login_csv(page: Page):
    test_data = get_csv_data()
    for row in test_data:
        page.goto("https://herokuapp.com")
        page.locator("#username").fill(row["username"])
        page.locator("#password").fill(row["password"])
        page.locator("button[type='submit']").click()
        if row["status"] == "valid":
            expect(page.locator(".flash.success")).to_be_visible()
        else:
            expect(page.locator(".flash.error")).to_be_visible()
