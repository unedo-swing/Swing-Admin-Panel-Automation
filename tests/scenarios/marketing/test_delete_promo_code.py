import pytest

from helpers.excel_helper import ExcelHelper
from config import PROMO_CODE_EXCEL_FILE
from flows.web.marketing.promo_code_flow import PromoCodeFlow
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow

TC_SHEET         = "DELETE_PROMO_CODE"

class TestDeletePromoCode:
    # @pytest.mark.run_only
    def test_delete_promo_list(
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
            promo_code_flow.delete_promo_code_by_code(row)
            dashboard_flow.logout()
            login_flow.generate_pdf()
    
            