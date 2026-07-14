import pytest
from helpers.excel_helper import ExcelHelper
from config import PROMO_CODE_EXCEL_FILE
from flows.web.golf_course.golf_course_flow import GolfCourseFlow
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow
from flows.ios.driving_range.driving_range_flow import DrivingRangeFlow
from flows.ios.tee_time.tee_time_flow import TeeTimeFlow

TC_SHEET = "UNAVAILABILITY_GOL_COURSE"

class TestUnavailabilityList:
    def test_set_new_unavailability(
        self,
        golf_course_flow: GolfCourseFlow,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow,
        driving_range_flow: DrivingRangeFlow,
        ios_tee_time_flow: TeeTimeFlow
    ):
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_rows_by_action(TC_SHEET)
        for row in rows:
            login_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
            login_flow.login_admin_panel()
            golf_course_flow.open_golf_courses_page()
            golf_course_flow.open_set_new_unavailability()
            golf_course_flow.set_new_unavailability(row)
            golf_course_flow.save_new_unavailability_list()
            dashboard_flow.logout()
            if row["UNAVAILABILITY_LIST_TYPE"] == "Driving range":
                driving_range_flow.open_book_explore_page()
                driving_range_flow.search_driving_range(row)
                driving_range_flow.verify_time_slot_disable(row)
            elif row["UNAVAILABILITY_LIST_TYPE"] == "Tee time":
                ios_tee_time_flow.open_golf_couse_details(row)
                ios_tee_time_flow.verify_time_slot_disable(row)
            ios_tee_time_flow.force_close_app()
            golf_course_flow.generate_pdf()