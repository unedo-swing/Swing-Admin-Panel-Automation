from pages.web.base_page import BasePage
from locators.web.golf_course.golf_course_locators import GolfCourseLocators as L


class GolfCoursePage(BasePage):
    """Golf Courses list page + unavailability-schedule dropdown.

    Every method below maps to a locator that actually exists in
    GolfCourseLocators.
    """

    # ── Page load ────────────────────────────────────────────────────────────────

    def wait_until_loaded(self, timeout: int = 15_000):
        self.wait_visible(L.golf_courses_page_title, timeout)
        self.step("Verify Golf Courses Page Loaded")

    def verify_page_title(self):
        self.expect_visible(L.golf_courses_page_title)
        self.step("Verify Page Title - Golf Courses")

    # ── Toolbar ──────────────────────────────────────────────────────────────────

    def search_golf_course(self, keyword: str):
        self.fill(L.golf_courses_search_input, keyword)
        self.step(f"Search Golf Course: {keyword}")

    def click_unavailability_schedule(self):
        self.click(L.unavailability_schedule_btn)
        self.step("Click Unavailability Schedule Button")

    def click_add_new_golf_course(self):
        self.click(L.add_new_golf_course_btn)
        self.step("Click Add New Golf Course Button")

    # ── Table headers ────────────────────────────────────────────────────────────

    def verify_table_header(self, header_text: str):
        self.expect_visible(L.table_header_by_text % header_text)
        self.step(f"Verify Table Header: {header_text}")

    # ── Table rows (by course name) ──────────────────────────────────────────────

    def verify_row_by_name(self, course_name: str):
        self.expect_visible(L.golf_course_row_by_name % course_name)
        self.step(f"Verify Row Exists: {course_name}")

    def is_row_visible(self, course_name: str, timeout: int = 5_000) -> bool:
        return self.is_visible(L.golf_course_row_by_name % course_name, timeout)

    def verify_course_name(self, course_name: str):
        self.expect_visible(L.golf_course_name_by_name % course_name)
        self.step(f"Verify Golf Course Name: {course_name}")

    def get_course_url(self, course_name: str) -> str:
        url = self.get_text(L.golf_course_url_by_name % course_name)
        self.step(f"Read URL for: {course_name}")
        return url

    def verify_course_url(self, course_name: str, expected_url: str):
        self.expect_text_contains(L.golf_course_url_by_name % course_name, expected_url)
        self.step(f"Verify URL '{expected_url}' for: {course_name}")

    def get_course_status(self, course_name: str) -> str:
        status = self.get_text(L.golf_course_status_by_name % course_name)
        self.step(f"Read Online Status for: {course_name}")
        return status

    def verify_course_status(self, course_name: str, expected_status: str):
        self.expect_text_contains(L.golf_course_status_by_name % course_name, expected_status)
        self.step(f"Verify Online Status '{expected_status}' for: {course_name}")

    # ── Row action menu (by course name) ─────────────────────────────────────────

    def open_action_menu(self, course_name: str):
        self.click(L.golf_course_action_menu_by_name % course_name)
        self.step(f"Open Action Menu for: {course_name}")

    def click_modify_golf_course(self, course_name: str):
        self.open_action_menu(course_name)
        self.click(L.golf_course_modify_btn_by_name % course_name)
        self.step(f"Click Modify Golf Course: {course_name}")

    # ── Table rows (by index) ────────────────────────────────────────────────────

    def verify_row_by_index(self, index: int):
        self.expect_visible(L.golf_course_row_by_index % index)
        self.step(f"Verify Row Exists (index {index})")

    def open_action_menu_by_index(self, index: int):
        self.click(L.golf_course_action_menu_by_index % index)
        self.step(f"Open Action Menu (index {index})")

    # ── Pagination ───────────────────────────────────────────────────────────────

    def click_pagination_prev(self):
        self.click(L.golf_courses_pagination_prev_btn)
        self.step("Click Pagination - Previous")

    def click_pagination_next(self):
        self.click(L.golf_courses_pagination_next_btn)
        self.step("Click Pagination - Next")

    def click_page_number(self, page_number: str):
        self.click(L.golf_courses_pagination_page_by_number % page_number)
        self.step(f"Click Page Number: {page_number}")

    def set_rows_per_page(self, count: str):
        self.fill(L.golf_courses_rows_per_page_input, count)
        self.step(f"Set Rows Per Page: {count}")

    # ── Unavailability-schedule dropdown ─────────────────────────────────────────

    def click_see_unavailability_list(self):
        self.click(L.see_unavailability_list_btn)
        self.step("Click See Unavailability List")

    def click_set_new_unavailability(self):
        self.click(L.set_new_unavailability_btn)
        self.step("Click Set New Unavailability")

    def click_see_affected_bookings(self):
        self.click(L.see_affected_bookings_btn)
        self.step("Click See Affected Bookings")
