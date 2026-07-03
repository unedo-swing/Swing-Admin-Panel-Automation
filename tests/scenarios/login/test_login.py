from SWING_ADMIN_PANEL.helpers.excel_helper import ExcelHelper
from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper
from SWING_ADMIN_PANEL.config import EXCEL_FILE
from SWING_ADMIN_PANEL.pages.login_page import LoginPage

SHEET = "LOGIN"


class TestLogin:

    def test_login_positive(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[0]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        login_page.wait_until_loaded()
        login_page.enter_email(row.get("EMAIL"))
        login_page.enter_password(row.get("PASSWORD"))
        login_page.click_login()
        login_page.verify_login_success()
