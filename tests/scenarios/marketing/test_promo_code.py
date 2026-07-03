from SWING_ADMIN_PANEL.helpers.excel_helper import ExcelHelper
from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper
from SWING_ADMIN_PANEL.config import EXCEL_FILE, ADMIN_EMAIL, ADMIN_PASSWORD
from SWING_ADMIN_PANEL.pages.login_page import LoginPage
from SWING_ADMIN_PANEL.pages.dashboard_page import DashboardPage
from SWING_ADMIN_PANEL.pages.sidemenu_page import SidemenuPage
from SWING_ADMIN_PANEL.pages.marketing.side_menu_marketing_page import SideMenuMarketingPage
from SWING_ADMIN_PANEL.pages.marketing.promo_code_list_page import PromoCodeListPage
from SWING_ADMIN_PANEL.pages.marketing.create_a_promo_code_page import CreateAPromoCodePage

import pytest

SHEET = "MARKETING_PROMO"


class TestMarketingPromoCode:

    # ── Navigation ─────────────────────────────────────────────────────────────

    def _login_and_navigate_to_promo_list(
        self,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        sidemenu_marketing: SideMenuMarketingPage,
        promo_code_list_page: PromoCodeListPage,
    ):
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()

        sidemenu.click_marketing()
        sidemenu_marketing.click_promo_code_list()

        promo_code_list_page.wait_until_loaded()
        promo_code_list_page.verify_page_title()

    # ── Form filler — fully driven from Excel row ──────────────────────────────

    def _fill_create_form(self, p: CreateAPromoCodePage, row: dict):

        # ── Promo code information ─────────────────────────────────────────────
        p.select_promo_type(row["PROMO_TYPE"])
        p.fill_title(row["PROMO_TITLE"])
        p.fill_code(row["PROMO_CODE"])
        p.fill_quantity(row["PROMO_QUANTITY"])
        p.click_category_select()
        p.select_category_option(row["PROMO_CATEGORY"])
        p.fill_description(row["DESCRIPTION"])

        # ── Amount & Limits ────────────────────────────────────────────────────
        p.select_amount_type(row["AMOUNT_TYPE"])
        if "Percentage" in row["AMOUNT_TYPE"]:
            p.fill_percentage_amount(row["AMOUNT_VALUE"])
        else:
            p.fill_fix_value_amount(row["AMOUNT_VALUE"])

        if row.get("MIN_PURCHASE"):
            p.toggle_min_purchase()
            p.fill_min_purchase_amount(row["MIN_PURCHASE"])

        if row.get("MAX_USAGE"):
            p.toggle_max_usage()
            p.fill_max_usage_count(row["MAX_USAGE"])

        if row.get("QUOTA_LIMIT"):
            p.toggle_quota_limit()
            p.fill_quota_limit(row["QUOTA_LIMIT"])

        # ── Eligibility ────────────────────────────────────────────────────────
        if row.get("GOLF_COURSE"):
            p.toggle_specific_golf_course()
            if row["GOLF_COURSE"].strip().lower() == "all":
                p.click_select_all_courses()
            else:
                if row.get("BAY_TYPE"):
                    p.select_bay_by_name(row["GOLF_COURSE"], row["BAY_TYPE"])
                else:
                    p.select_course_by_name(row["GOLF_COURSE"])

        if row.get("TOURNAMENT"):
            p.toggle_specific_tournament()
            p.select_tournament_by_name(row["TOURNAMENT"])

        if row.get("PLAYER_NAME"):
            p.search_and_select_player(row["PLAYER_NAME"])

        # ── Schedule validity ──────────────────────────────────────────────────
        schedule = row["SCHEDULE_TYPE"]
        if schedule == "Date Range":
            p.select_schedule_date_range()
            p.fill_start_date(row["START_DATE"])
            p.fill_end_date(row["END_DATE"])
        else:
            p.select_schedule_duration()
            p.fill_duration_value(row["DURATION_VAL"])
            p.select_duration_unit(row["DURATION_UNIT"])

        # ── Time validity ──────────────────────────────────────────────────────
        if row.get("START_TIME") and row.get("END_TIME"):
            p.toggle_time_validity()
            hh_s, mm_s = row["START_TIME"].split(":")
            hh_e, mm_e = row["END_TIME"].split(":")
            p.fill_start_time(hh_s, mm_s)
            p.fill_end_time(hh_e, mm_e)

        # ── Day validity ───────────────────────────────────────────────────────
        if row.get("DAY_VALIDITY"):
            p.toggle_day_validity()
            day_map = {
                "Sunday":         p.select_day_sunday,
                "Monday":         p.select_day_monday,
                "Tuesday":        p.select_day_tuesday,
                "Wednesday":      p.select_day_wednesday,
                "Thursday":       p.select_day_thursday,
                "Friday":         p.select_day_friday,
                "Saturday":       p.select_day_saturday,
                "Public Holiday": p.select_day_public_holiday,
            }
            for day in row["DAY_VALIDITY"].split(","):
                fn = day_map.get(day.strip())
                if fn:
                    fn()

        # ── Booking validity ───────────────────────────────────────────────────
        if row.get("BOOKING_MIN_DAYS"):
            p.toggle_booking_validity()
            p.fill_booking_validity_days(row["BOOKING_MIN_DAYS"])

    # ── Shared loop runner ─────────────────────────────────────────────────────

    def _run_create_promo_row(
        self, row: dict,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        sidemenu_marketing: SideMenuMarketingPage,
        promo_code_list_page: PromoCodeListPage,
        create_promo_page: CreateAPromoCodePage,
    ):
        pdf_report.set_metadata(row["TC_ID"], row["TC_NAME"])
        promo_code_list_page.click_create_new_promo_code()
        create_promo_page.verify_header_title()
        self._fill_create_form(create_promo_page, row)
        create_promo_page.click_save()
        promo_code_list_page.wait_until_loaded()
        promo_code_list_page.search_promo_code(row["PROMO_CODE"])
        promo_code_list_page.verify_row_by_code(row["PROMO_CODE"])

    # ── TC_ADM_012: Create general Driving Range promo code ───────────────────
    @pytest.mark.skip(reason="TC_ADM_012 - Create General Driving Range Promo Code")
    def test_create_promo_code(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        sidemenu_marketing: SideMenuMarketingPage,
        promo_code_list_page: PromoCodeListPage,
        create_promo_page: CreateAPromoCodePage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_all_rows(SHEET)
        row  = rows[0]
        pdf_report.set_metadata(row["TC_ID"], row["TC_NAME"])

        self._login_and_navigate_to_promo_list(
            login_page, dashboard, sidemenu, sidemenu_marketing, promo_code_list_page
        )

        promo_code_list_page.click_create_new_promo_code()
        create_promo_page.verify_header_title()

        self._fill_create_form(create_promo_page, row)
        create_promo_page.click_save()

        promo_code_list_page.wait_until_loaded()
        promo_code_list_page.search_promo_code(row["PROMO_CODE"])
        promo_code_list_page.verify_row_by_code(row["PROMO_CODE"])

    # ── TC_ADM_013: Create Driving Range promo with specific golf course ───────

    def test_create_driving_range_promo_code(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        sidemenu_marketing: SideMenuMarketingPage,
        promo_code_list_page: PromoCodeListPage,
        create_promo_page: CreateAPromoCodePage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_all_rows(SHEET)
        row  = rows[1]
        pdf_report.set_metadata(row["TC_ID"], row["TC_NAME"])

        self._login_and_navigate_to_promo_list(
            login_page, dashboard, sidemenu, sidemenu_marketing, promo_code_list_page
        )

        promo_code_list_page.click_create_new_promo_code()
        create_promo_page.verify_header_title()

        self._fill_create_form(create_promo_page, row)
        create_promo_page.click_save()

        promo_code_list_page.wait_until_loaded()
        promo_code_list_page.search_promo_code(row["PROMO_CODE"])
        promo_code_list_page.verify_row_by_code(row["PROMO_CODE"])

    # ── TC_ADM_014: Create Tee Time promo with time & day validity ────────────

    def test_create_tee_time_promo_code(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        sidemenu_marketing: SideMenuMarketingPage,
        promo_code_list_page: PromoCodeListPage,
        create_promo_page: CreateAPromoCodePage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_all_rows(SHEET)
        row  = rows[2]
        pdf_report.set_metadata(row["TC_ID"], row["TC_NAME"])

        self._login_and_navigate_to_promo_list(
            login_page, dashboard, sidemenu, sidemenu_marketing, promo_code_list_page
        )

        promo_code_list_page.click_create_new_promo_code()
        create_promo_page.verify_header_title()

        self._fill_create_form(create_promo_page, row)
        create_promo_page.click_save()

        promo_code_list_page.wait_until_loaded()
        promo_code_list_page.search_promo_code(row["PROMO_CODE"])
        promo_code_list_page.verify_row_by_code(row["PROMO_CODE"])

    # ── TC_ADM_015: Create Tournament promo with duration after redeem ─────────
    @pytest.mark.skip
    def test_create_tournament_promo_code(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        sidemenu_marketing: SideMenuMarketingPage,
        promo_code_list_page: PromoCodeListPage,
        create_promo_page: CreateAPromoCodePage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_all_rows(SHEET)
        row  = rows[3]
        pdf_report.set_metadata(row["TC_ID"], row["TC_NAME"])

        self._login_and_navigate_to_promo_list(
            login_page, dashboard, sidemenu, sidemenu_marketing, promo_code_list_page
        )

        promo_code_list_page.click_create_new_promo_code()
        create_promo_page.verify_header_title()

        self._fill_create_form(create_promo_page, row)
        create_promo_page.click_save()

        promo_code_list_page.wait_until_loaded()
        promo_code_list_page.search_promo_code(row["PROMO_CODE"])
        promo_code_list_page.verify_row_by_code(row["PROMO_CODE"])
        
    @pytest.mark.forOps
    def test_create_promo_code(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        sidemenu_marketing: SideMenuMarketingPage,
        promo_code_list_page: PromoCodeListPage,
        create_promo_page: CreateAPromoCodePage,
    ):
        rows = ExcelHelper(EXCEL_FILE).get_all_rows(SHEET)
        self._login_and_navigate_to_promo_list(
            login_page, dashboard, sidemenu, sidemenu_marketing, promo_code_list_page
        )
        for row in rows:
            if row.get("ACTION") != "run":
                continue
            self._run_create_promo_row(
                row, pdf_report,
                login_page, dashboard, sidemenu, sidemenu_marketing,
                promo_code_list_page, create_promo_page,
            )
            
