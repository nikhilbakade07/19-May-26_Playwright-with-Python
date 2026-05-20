from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self._username = page.locator("#username")
        self._password = page.locator("#password")
        self._submit = page.locator("button[type='submit']")
        self._flash_msg = page.locator("#flash")

    def navigate(self, url: str):
        self.page.goto(url)

    def login(self, user: str, pasw: str):
        self._username.fill(user)
        self._password.fill(pasw)
        self._submit.click()

    def get_flash_text(self) -> str:
        return self._flash_msg.text_content()
