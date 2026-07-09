import pytest

from helpers.excel_helper import ExcelHelper
from config import PROMO_CODE_EXCEL_FILE
from flows.web.marketing.promo_code_flow import PromoCodeFlow
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow

TC_SHEET         = "TEST_CASE"
GOLF_SHEET       = "GOLF_COURSE"
TOURNAMENT_SHEET = "TOURNAMENT"
BXGY_SHEET       = "BXGY_CONDITION"



class TestCreatePromoCode:

    @pytest.mark.skip
    def test_create_promo_code_with_tc_id(
        self,
        promo_code_flow: PromoCodeFlow,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow
    ):
        TC_ID = "TC_ADM_016"
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_all_rows(TC_SHEET)
        for row in rows:
            if row["TC_ID"] == TC_ID:
                promo_code_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
                login_flow.login_admin_panel()
                promo_code_flow.open_create_promo_code_page()
                promo_code_flow.fill_promo_information(row)
                promo_code_flow.fill_amount(row)
                promo_code_flow.fill_limit(row)
                if row["PROMO_TYPE"] == "Tournament":
                    rows_eligility = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_all_rows(TOURNAMENT_SHEET)
                else:
                    rows_eligility = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_all_rows(GOLF_SHEET)
                for i,row_eligility in enumerate(rows_eligility):
                    if row_eligility["TC_ID"] == TC_ID:
                        promo_code_flow.fill_eligibility_specific_course(row_eligility,i)
                promo_code_flow.fill_eligibilty_schedule(row)
                promo_code_flow.save_promo_code(row)
                dashboard_flow.logout()
    
    
    # @pytest.mark.skip
    def test_create_promo_code(
        self,
        promo_code_flow: PromoCodeFlow,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow
    ):
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_rows_by_action(TC_SHEET)
        for row in rows:
            counter = 0
            TC_ID = row["TC_ID"]
            conditions = None
            promo_code_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
            login_flow.login_admin_panel()
            promo_code_flow.open_create_promo_code_page()
            promo_code_flow.fill_promo_information(row)
            if row["AMOUNT_TYPE"] == "Buy x":
                conditions = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_all_rows(BXGY_SHEET)
                print(conditions)
            promo_code_flow.fill_amount(row, conditions)
            promo_code_flow.fill_limit(row)
            if row["PROMO_TYPE"] == "Tournament":
                rows_eligility = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_all_rows(TOURNAMENT_SHEET)
            else:
                rows_eligility = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_all_rows(GOLF_SHEET)
            for row_eligility in rows_eligility:
                if row_eligility["TC_ID"] == TC_ID:
                    promo_code_flow.fill_eligibility_specific_course(row_eligility,counter)
                    counter += 1
            promo_code_flow.fill_eligibilty_schedule(row)
            promo_code_flow.save_promo_code(row)
            dashboard_flow.logout()
            promo_code_flow.generate_pdf()

