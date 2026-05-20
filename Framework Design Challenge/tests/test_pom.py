from pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger()

def test_valid_pom_login(page_context, config):
    logger.info("Starting POM base test case validation execution pattern.")
    login_p = LoginPage(page_context)
    login_p.navigate(config["base_url"])
    login_p.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in login_p.get_flash_text()
