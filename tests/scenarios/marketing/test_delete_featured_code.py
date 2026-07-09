import pytest

from helpers.excel_helper import ExcelHelper
from config import PROMO_CODE_EXCEL_FILE
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow
from flows.web.marketing.featured_promo_flow import FeaturedPromoFlow

TC_SHEET         = "DELETE_FEATURED_PROMO"

class TestDeleteFeaturedPromo:
    @pytest.mark.run_only
    def test_delete_feaatured_promo(
        self,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow,
        featured_promo_flow: FeaturedPromoFlow
    ):
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_rows_by_action(TC_SHEET)
        for row in rows:
            login_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
            login_flow.login_admin_panel()
            featured_promo_flow.open_menu_featured_promo(row)
            featured_promo_flow.delete_featured_promo_golf_course(row)
            dashboard_flow.logout()
            login_flow.generate_pdf()
            