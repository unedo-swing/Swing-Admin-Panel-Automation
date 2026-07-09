import pytest
from config import PROMO_CODE_EXCEL_FILE
from helpers.excel_helper import ExcelHelper

from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow
from flows.web.marketing.promo_code_flow import PromoCodeFlow


TC_SHEET = "BULK_PROMO_CODE"

class TestBulkPromoCode:
    # @pytest.mark.skip
    def test_bulk_promo_code_by_row(
        self,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow,
        promo_code_flow: PromoCodeFlow
    ):
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_rows_by_action(TC_SHEET)
        for row in rows:
            login_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
            login_flow.login_admin_panel()
            promo_code_flow.open_promo_code_list_page()
            promo_code_flow.duplicate_promo_code_by_row(row)
            promo_code_flow.fill_bulk_promo_code_by_row(row)
            promo_code_flow.duplicate_promo(row)
            dashboard_flow.logout()
            login_flow.generate_pdf()
        
    
    @pytest.mark.skip
    def test_bulk_promo_code_by_action(
        self,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow,
        promo_code_flow: PromoCodeFlow
    ):
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_rows_by_action(TC_SHEET)
        for row in rows:
            login_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
            login_flow.login_admin_panel()
            promo_code_flow.open_promo_code_list_page()
            promo_code_flow.duplicate_promo_by_action(row)
            promo_code_flow.fill_bulk_promo_code_by_action(row)
            promo_code_flow.duplicate_promo(row)
            dashboard_flow.logout()
            login_flow.generate_pdf()