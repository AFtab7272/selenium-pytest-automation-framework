from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger()

class LoginPage(BasePage):

    # Locators
    username_input = (By.ID, "username")
    password_input = (By.ID, "password")
    login_button = (By.ID, "loginBtn")
    error_message = (By.ID, "error")

    # Actions
    def enter_username(self, username):
        self.enter_text(self.username_input, username)

    def enter_password(self, password):
        self.enter_text(self.password_input, password)

    def click_login(self):
        self.click(self.login_button)

    def get_error_message(self):
        return self.get_text(self.error_message)