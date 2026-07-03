from SWING_ADMIN_PANEL.helpers.excel_helper import ExcelHelper
from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper
from SWING_ADMIN_PANEL.config import EXCEL_FILE, ADMIN_EMAIL, ADMIN_PASSWORD
from SWING_ADMIN_PANEL.pages.login_page import LoginPage
from SWING_ADMIN_PANEL.pages.dashboard_page import DashboardPage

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
