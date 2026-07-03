from SWING_ADMIN_PANEL.helpers.excel_helper import ExcelHelper
from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper
from SWING_ADMIN_PANEL.config import EXCEL_FILE, ADMIN_EMAIL, ADMIN_PASSWORD
from SWING_ADMIN_PANEL.pages.login_page import LoginPage
from SWING_ADMIN_PANEL.pages.dashboard_page import DashboardPage
from SWING_ADMIN_PANEL.pages.sidemenu_page import SidemenuPage
from SWING_ADMIN_PANEL.pages.online_bookings_page import OnlineBookingsPage

SHEET = "ONLINE_BOOKINGS"


class TestOnlineBookings:

    def test_open_online_bookings_upcoming_finished(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[0]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Open sidebar and navigate to Online Bookings
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()

        sidemenu.click_online_bookings()
        # online_bookings_page.click_driving_range_menu()
        online_bookings_page.click_upcoming_finished()

        # Verify page loaded
        online_bookings_page.wait_until_loaded()
        online_bookings_page.verify_page_title()

        # Verify table headers
        online_bookings_page.verify_upcoming_table_headers()

    def test_open_cancelled_tab(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[1]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Open sidebar and navigate to Online Bookings > Cancelled
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()

        sidemenu.click_online_bookings()
        # online_bookings_page.click_driving_range_menu()
        online_bookings_page.click_cancelled()

        # Verify cancelled table headers
        online_bookings_page.verify_cancelled_table_headers()

    def test_open_rescheduled_tab(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[2]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Open sidebar and navigate to Online Bookings > Rescheduled
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()

        sidemenu.click_online_bookings()
        # online_bookings_page.click_driving_range_menu()
        online_bookings_page.click_rescheduled()

        # Verify rescheduled table headers
        online_bookings_page.verify_rescheduled_table_headers()

    def test_open_tee_time_tab(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[3]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Open sidebar and navigate to Online Bookings > Tee Time
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()

        sidemenu.click_online_bookings()
        online_bookings_page.click_tee_time()

        # Verify Tee Time page
        online_bookings_page.wait_tee_time_loaded()
        online_bookings_page.verify_tee_time_page_title()
        online_bookings_page.verify_tee_time_table_headers()

    def test_search_booking_by_keyword(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[4]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Navigate to Upcoming & Finished
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()
        sidemenu.click_online_bookings()
        online_bookings_page.click_upcoming_finished()
        online_bookings_page.wait_until_loaded()

        # Search by keyword (player name or booking ID)
        online_bookings_page.search_booking(row.get("KEYWORD"))
        online_bookings_page.verify_page_title()

        # Verify the searched player row appears
        online_bookings_page.verify_row_by_player(row.get("KEYWORD"))

    def test_filter_by_date_preset(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[5]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Navigate to Upcoming & Finished
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()
        sidemenu.click_online_bookings()
        online_bookings_page.click_upcoming_finished()
        online_bookings_page.wait_until_loaded()

        # Open date picker and select preset
        online_bookings_page.click_date_range_input()
        online_bookings_page.click_date_preset(row.get("DATE_FILTER"))

        # Verify page title and table headers still visible after filter applied
        online_bookings_page.verify_page_title()
        online_bookings_page.verify_upcoming_table_headers()

    def test_export_bookings(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[6]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Navigate to Upcoming & Finished
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()
        sidemenu.click_online_bookings()
        online_bookings_page.click_upcoming_finished()
        online_bookings_page.wait_until_loaded()

        # Click Export
        online_bookings_page.click_export()

        # Page should remain on the same view
        online_bookings_page.verify_page_title()

    def test_view_booking_detail(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        online_bookings_page: OnlineBookingsPage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_rows_by_action(SHEET, "run")
        row  = rows[7]
        pdf_report.set_metadata(row.get("TC_ID"), row.get("TC_NAME"))

        # Login
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        # Navigate to Upcoming & Finished
        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()
        sidemenu.click_online_bookings()
        online_bookings_page.click_upcoming_finished()
        online_bookings_page.wait_until_loaded()

        # Click the row to open the booking detail modal
        online_bookings_page.click_row_by_player(row.get("PLAYER_NAME"))
        online_bookings_page.verify_modal_opened()

        # ── Booking Summary ────────────────────────────────────────────────────
        online_bookings_page.verify_modal_booking_number(row.get("BOOKING_NUMBER"))
        online_bookings_page.verify_modal_booking_status(row.get("BOOKING_STATUS"))
        online_bookings_page.verify_modal_golf_course(row.get("GOLF_COURSE"))
        online_bookings_page.verify_modal_date(row.get("BOOKING_DATE"))
        online_bookings_page.verify_modal_times(row.get("BOOKING_TIMES"))
        online_bookings_page.verify_modal_bays(row.get("BAYS"))

        # ── Player Info ────────────────────────────────────────────────────────
        online_bookings_page.verify_modal_player_name(row.get("PLAYER_NAME"))

        # ── Sections visible ───────────────────────────────────────────────────
        online_bookings_page.verify_modal_items_section()
        online_bookings_page.verify_modal_notes_section()
        online_bookings_page.verify_modal_assigned_bays_section()
        online_bookings_page.verify_modal_payment_summary_section()

        # ── Payment ────────────────────────────────────────────────────────────
        online_bookings_page.verify_modal_subtotal(row.get("SUBTOTAL"))
        online_bookings_page.verify_modal_total(row.get("TOTAL"))

        # Close modal
        online_bookings_page.click_modal_done()
