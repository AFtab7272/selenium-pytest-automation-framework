from openpyxl import Workbook

def create_test_excel():

    wb = Workbook()
    sheet = wb.active

    sheet.title = "Users"

    # Header
    sheet.append(["Name", "Email", "Role"])

    # Test data
    sheet.append(["John Doe", "john@test.com", "Admin"])
    sheet.append(["Mike Smith", "mike@test.com", "User"])

    file_path = "data/test_users.xlsx"
    wb.save(file_path)

    return file_path