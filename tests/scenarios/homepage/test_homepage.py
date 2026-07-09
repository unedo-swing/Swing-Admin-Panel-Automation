from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE, ADMIN_EMAIL, ADMIN_PASSWORD
from pages.web.login.login_page import LoginPage
from pages.web.dashboard.dashboard_page import DashboardPage

SHEET = "HOMEPAGE"


class TestHomepage:

    def test_verify_homepage(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[0]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        dashboard.wait_until_loaded()
        dashboard.verify_page_elements()
        dashboard.click_hamburger_menu()
