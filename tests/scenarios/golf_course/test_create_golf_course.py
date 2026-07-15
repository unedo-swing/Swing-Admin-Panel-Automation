import pytest

from helpers.excel_helper import ExcelHelper
from config import PROMO_CODE_EXCEL_FILE
from flows.web.golf_course.golf_course_flow import GolfCourseFlow
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow

TC_SHEET = "CREATE_GOLF_COURSE"
TC_ID_DRIVING_RANGE_ONLY = "TC_GC_00002"


class TestCreateGolfCourse:
    def test_create_golf_course_with_driving_range_only(
        self,
        login_flow: LoginFlow,
        dashboard_flow: DashboardFlow,
        golf_course_flow: GolfCourseFlow,
    ):
        rows = ExcelHelper(PROMO_CODE_EXCEL_FILE).get_rows_by_action(TC_SHEET)
        for row in rows:
            login_flow.init_pdf(row["TC_ID"], row["TC_NAME"])
            login_flow.login_admin_panel()
            golf_course_flow.open_golf_courses_page()
            golf_course_flow.open_create_new_golf_course()
            golf_course_flow.fill_golf_course_profile(row)
            golf_course_flow.configure_driving_range_photos(row)
            golf_course_flow.configure_driving_range_settings(row)
            golf_course_flow.configure_rentals_add_ons_driving_range(row)
            # # dashboard_flow.logout()
            # login_flow.generate_pdf()
