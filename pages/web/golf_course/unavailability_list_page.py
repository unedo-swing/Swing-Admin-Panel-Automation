from pages.web.base_page import BasePage
from locators.web.golf_course.unavailablity_list_locators import UnavailabilityListLocators as L





class UnavailabilityListPage(BasePage):

    # ══════════════════════════════════════════════════════════════════════════
    # Unavailability list modal
    # ══════════════════════════════════════════════════════════════════════════

    def verify_list_modal(self, timeout: int = 10_000):
        self.wait_visible(L.unavailability_list_title, timeout)
        self.step("Verify Unavailability List Modal Opened")

    def close_list_modal(self):
        self.click(L.unavailability_list_close_btn)
        self.step("Close Unavailability List Modal")

    def verify_finished_heading(self):
        self.expect_visible(L.unavailability_finished_heading)
        self.step("Verify Finished Section Heading")

    # ── Tabs ─────────────────────────────────────────────────────────────────────

    def click_tab_driving_ranges_virtual_golfs(self):
        self.click(L.driving_ranges_virtual_golfs_tab)
        self.step("Click Tab - Driving ranges / Virtual golfs")

    def click_tab_golf_courses_tee_times(self):
        self.click(L.golf_courses_tee_times_tab)
        self.step("Click Tab - Golf courses / Tee times")

    # ── Entries (by 1-based index) ───────────────────────────────────────────────

    def verify_entry(self, index: int):
        self.expect_visible(L.unavailability_entry_by_index % index)
        self.step(f"Verify Unavailability Entry #{index}")

    def get_entry_course_name(self, index: int) -> str:
        name = self.get_text(L.unavailability_course_name_by_index % index)
        self.step(f"Read Entry #{index} Course Name")
        return name

    def get_entry_date_range(self, index: int) -> str:
        date_range = self.get_text(L.unavailability_date_range_by_index % index)
        self.step(f"Read Entry #{index} Date Range")
        return date_range

    def get_entry_time_range(self, index: int) -> str:
        time_range = self.get_text(L.unavailability_time_range_by_index % index)
        self.step(f"Read Entry #{index} Time Range")
        return time_range

    def click_set_new_unavailability(self):
        self.click(L.set_new_unavailability_btn)
        self.step("Click Set New Unavailability")

    # ══════════════════════════════════════════════════════════════════════════
    # Set new unavailability modal
    # ══════════════════════════════════════════════════════════════════════════

    def verify_set_modal(self, timeout: int = 10_000):
        self.wait_visible(L.set_unavailability_modal_title, timeout)
        self.step("Verify Set New Unavailability Modal Opened")

    def close_set_modal(self):
        self.click(L.set_unavailability_modal_close_btn)
        self.step("Close Set New Unavailability Modal")

    # ── Location ─────────────────────────────────────────────────────────────────

    def verify_location_heading(self):
        self.expect_visible(L.location_section_heading)
        self.step("Verify Location Section Heading")

    def verify_location_placeholder(self):
        self.expect_visible(L.location_select_placeholder)
        self.step("Verify Location Placeholder Visible")

    def select_location(self, location: str):
        self.fill(L.location_select_search_input, location)
        self.press_enter(L.location_select_search_input)
        self.step(f"Select Location: {location}")
    
    def select_bay_type(self, bay_type: str):
        if bay_type:
            self.fill(L.bay_type_search_input, bay_type)
            self.press_enter()
            self.step(f"Select Bay Type: {bay_type}")

    # ── Date & time duration ─────────────────────────────────────────────────────

    def verify_date_time_duration_heading(self):
        self.expect_visible(L.date_time_duration_heading)
        self.step("Verify Date & Time Duration Heading")

    def set_start_date(self, date):
        iso = self._to_iso_date(date)
        self.fill(L.start_date_input, iso)
        self.step(f"Set Start Date: {iso}")

    def set_end_date(self, date):
        iso = self._to_iso_date(date)
        self.fill(L.end_date_input, iso)
        self.step(f"Set End Date: {iso}")

    def verify_tee_time_rules_warning(self):
        self.expect_visible(L.tee_time_rules_warning_text)
        self.step("Verify 'Set tee time sessions rules first' Warning")

    def set_start_time(self, times: str):
        time = times.split(":")
        self.fill(L.start_time_hour_input, time[0])
        self.fill(L.start_time_minute_input, time[1])
        self.step(f"Set Start Time: {time}")

    def set_end_time(self, times: str):
        time = times.split(":")
        self.fill(L.end_time_hour_input, time[0])
        self.fill(L.end_time_minute_input, time[1])
        self.step(f"Set End Time: {times}")

    # ── Unavailable tee times (per-session slot picker) ──────────────────────────

    def verify_tee_times_section(self):
        self.expect_visible(L.unavailable_tee_times_label)
        self.step("Verify Unavailable Tee Times Section")

    def select_all_day_session(self):
        self.click(L.day_session_select_all_checkbox)
        self.step("Select All - Day Session")

    def select_all_night_session(self):
        self.click(L.night_session_select_all_checkbox)
        self.step("Select All - Night Session")

    def toggle_tee_time_slot(self, time_range: str):
        self.click(L.tee_time_slot_checkbox_by_text % time_range)
        self.step(f"Toggle Tee Time Slot: {time_range}")

    def toggle_tee_time_slot_in_session(self, session: str, time_range: str):
        self.click(L.tee_time_slot_checkbox_by_session_and_text % (session, session, time_range))
        self.step(f"Toggle Tee Time Slot: {time_range} ({session})")

    # ── Message ──────────────────────────────────────────────────────────────────

    def verify_message_heading(self):
        self.expect_visible(L.message_section_heading)
        self.step("Verify Message Section Heading")

    def fill_message(self, message: str):
        self.fill(L.unavailability_message_textarea, message)
        self.step(f"Fill Unavailability Message: {message}")

    # ── Footer ───────────────────────────────────────────────────────────────────

    def click_save(self):
        self.click(L.set_unavailability_save_btn)
        self.step("Click Save Unavailability")

    def click_cancel(self):
        self.click(L.set_unavailability_cancel_btn)
        self.step("Click Cancel Unavailability")
