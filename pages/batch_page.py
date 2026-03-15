from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class BatchPage(BasePage):

    upload_input = (By.ID, "fileUpload")

    def upload_file(self, file_path):
        element = self.find_element(self.upload_input)
        element.send_keys(file_path)