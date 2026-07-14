import pytest

from helpers.excel_helper import ExcelHelper
from config import PROMO_CODE_EXCEL_FILE
from flows.web.marketing.featured_promo_flow import FeaturedPromoFlow
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow
from flows.ios.tee_time.tee_time_flow import TeeTimeFlow as iosTeeTimeFlow
from flows.ios.featured_promos.featured_promos_flow import FeaturedPromosFlow as iosFeaturedPromosFlow

TC_SHEET = "FEATURED_PROMO"

class TestFeaturedPromoIosCheck:
    # @pytest.mark.skip
    def test_set_featured_promo(
        self,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow,
        featured_promo_flow: FeaturedPromoFlow,
        ios_tee_time_flow: iosTeeTimeFlow,
        ios_featured_promo_flow: iosFeaturedPromosFlow
    ):
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_rows_by_action(TC_SHEET)
        for row in rows:
            login_flow.login_admin_panel()
            login_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
            featured_promo_flow.open_menu_featured_promo(row)
            featured_promo_flow.set_featured_promo_golf_course(row)
            dashboard_flow.logout()
            ios_tee_time_flow.see_all_featured_promo(row)
            ios_featured_promo_flow.verify_visible_featured_promo(row)
            login_flow.generate_pdf()
        
        