import pytest
from SWING_ADMIN_PANEL.helpers.excel_helper import ExcelHelper
from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper
from SWING_ADMIN_PANEL.config import EXCEL_FILE, ADMIN_EMAIL, ADMIN_PASSWORD
from SWING_ADMIN_PANEL.pages.login_page import LoginPage
from SWING_ADMIN_PANEL.pages.dashboard_page import DashboardPage
from SWING_ADMIN_PANEL.pages.sidemenu_page import SidemenuPage
from SWING_ADMIN_PANEL.pages.swing_pass_page import SwingPassPage

SHEET = "SWING_PASS"


class TestSwingPass:

    # @pytest.mark.run_only
    def test_open_swing_pass_via_hamburger(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        swing_pass_page: SwingPassPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[0]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Verify dashboard then open sidebar
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()

        # Navigate to Swing Pass
        sidemenu.click_swing_pass()
        swing_pass_page.click_subscribed_members()
        swing_pass_page.click_bulk_inject_tab()
        swing_pass_page.click_clear_all()
        
        swing_pass_page.click_add_row()
        swing_pass_page.fill_player_name(1, "QA Auto Mation")
        is_active = swing_pass_page.verify_toaster_row_player_active_subscription(1, "QA Auto Mation")
        if not is_active:
            swing_pass_page.fill_duration(1, "3")
            swing_pass_page.fill_full_name(1, "Bang Dodo")
            swing_pass_page.fill_photo(1, '/Users/ignasss08/Automation_Testing/SWING_ADMIN_PANEL/Data Files/photo/Swing-icon.png')
            swing_pass_page.fill_notes(1, "Test Inject")
        
        swing_pass_page.click_submit_bulk_inject()
        
        
        
        
