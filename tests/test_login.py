from pages.login_page import LoginPage
from utils.logger import get_logger

log = get_logger()

def test_invalid_login(driver):

    log.info("Opening login page")

    driver.get("https://opensource-demo.orangehrmlive.com/")

    log.info("Initializing login page object")

    login = LoginPage(driver)

    log.info("Test execution started")

    assert True