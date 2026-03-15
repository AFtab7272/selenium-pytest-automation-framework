from pages.batch_page import BatchPage
from utils.excel_utils import create_test_excel


def test_batch_upload(driver):

    file_path = create_test_excel()

    assert file_path is not None