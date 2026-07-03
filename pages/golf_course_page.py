from SWING_ADMIN_PANEL.pages.base_page import BasePage
from SWING_ADMIN_PANEL.locators.golf_course_locators import GolfCourseLocators


class GolfCoursePage(BasePage):

    # ══════════════════════════════════════════════════════════════════════════
    # Golf Courses List Page
    # ══════════════════════════════════════════════════════════════════════════

    def wait_until_loaded(self, timeout: int = 15_000):
        self.wait_visible(GolfCourseLocators.golf_courses_page_title, timeout)
        self.step("Verify Golf Courses Page Loaded")

    def verify_page_title(self):
        self.expect_visible(GolfCourseLocators.golf_courses_page_title)
        self.step("Verify Page Title - Golf Courses")

    def search_golf_course(self, keyword: str):
        self.fill(GolfCourseLocators.golf_courses_search_input, keyword)
        self.step(f"Search Golf Course: {keyword}")

    def click_unavailability_schedule(self):
        self.click(GolfCourseLocators.btn_unavailability_schedule)
        self.step("Click Unavailability Schedule Button")

    def click_add_new_golf_course(self):
        self.click(GolfCourseLocators.btn_add_new_golf_course)
        self.step("Click Add New Golf Course Button")

    # ── Table headers ──────────────────────────────────────────────────────────

    def verify_table_headers(self):
        self.expect_visible(GolfCourseLocators.th_number)
        self.expect_visible(GolfCourseLocators.th_golf_course_name)
        self.expect_visible(GolfCourseLocators.th_url)
        self.expect_visible(GolfCourseLocators.th_online_status)
        self.expect_visible(GolfCourseLocators.th_action)
        self.step("Verify Golf Courses Table Headers")

    # ── Table row assertions ───────────────────────────────────────────────────

    def verify_row_by_course(self, course_name: str):
        self.expect_visible(GolfCourseLocators.tbl_row_by_course % course_name)
        self.step(f"Verify Row Exists: {course_name}")

    def verify_col_course_name(self, course_name: str):
        self.expect_visible(GolfCourseLocators.tbl_col_golf_course_name % (course_name, course_name))
        self.step(f"Verify Golf Course Name Column: {course_name}")

    def verify_col_url(self, course_name: str, url: str):
        self.expect_visible(GolfCourseLocators.tbl_col_url % (course_name, url))
        self.step(f"Verify URL Column: {url}")

    def verify_col_status(self, course_name: str, status: str):
        self.expect_visible(GolfCourseLocators.tbl_col_online_status % (course_name, status))
        self.step(f"Verify Online Status: {status} for {course_name}")

    def verify_col_status_available(self, course_name: str):
        self.expect_visible(GolfCourseLocators.tbl_col_status_available % course_name)
        self.step(f"Verify Status AVAILABLE: {course_name}")

    def verify_col_status_unavailable(self, course_name: str):
        self.expect_visible(GolfCourseLocators.tbl_col_status_unavailable % course_name)
        self.step(f"Verify Status UNAVAILABLE: {course_name}")

    # ── Action dropdown ────────────────────────────────────────────────────────

    def click_action_dropdown(self, course_name: str):
        self.click(GolfCourseLocators.tbl_col_action_dropdown % course_name)
        self.step(f"Click Action Dropdown for: {course_name}")

    def click_modify_golf_course(self, course_name: str):
        self.click(GolfCourseLocators.tbl_col_action_modify % course_name)
        self.step(f"Click Modify Golf Course: {course_name}")

    # ── Pagination ─────────────────────────────────────────────────────────────

    def click_pagination_prev(self):
        self.click(GolfCourseLocators.pagination_prev)
        self.step("Click Pagination - Previous")

    def click_pagination_next(self):
        self.click(GolfCourseLocators.pagination_next)
        self.step("Click Pagination - Next")

    def verify_active_page(self, page_number: str):
        self.expect_text(GolfCourseLocators.pagination_active, page_number)
        self.step(f"Verify Active Page: {page_number}")

    def click_page_number(self, page_number: str):
        self.click(GolfCourseLocators.pagination_page_number % page_number)
        self.step(f"Click Page Number: {page_number}")

    def set_per_page(self, count: str):
        self.fill(GolfCourseLocators.pagination_per_page_input, count)
        self.step(f"Set Items Per Page: {count}")

    # ══════════════════════════════════════════════════════════════════════════
    # Unavailability Schedule — dropdown buttons
    # ══════════════════════════════════════════════════════════════════════════

    def click_see_unavailability_list(self):
        self.click(GolfCourseLocators.btn_see_unavailability_list)
        self.step("Click See Unavailability List")

    def click_set_new_unavailability(self):
        self.click(GolfCourseLocators.btn_set_new_unavailability)
        self.step("Click Set New Unavailability")

    def click_see_affected_bookings(self):
        self.click(GolfCourseLocators.btn_see_affected_bookings)
        self.step("Click See Affected Bookings")

    # ── Unavailability List modal ──────────────────────────────────────────────

    def verify_unavailability_list_modal(self, timeout: int = 10_000):
        self.wait_visible(GolfCourseLocators.unavailability_list_modal_title, timeout)
        self.step("Verify Unavailability List Modal Opened")

    def close_unavailability_list_modal(self):
        self.click(GolfCourseLocators.unavailability_list_close_btn)
        self.step("Close Unavailability List Modal")

    def click_tab_driving_ranges_virtual_golfs(self):
        self.click(GolfCourseLocators.tab_driving_ranges_virtual_golfs)
        self.step("Click Tab - Driving Ranges / Virtual Golfs")

    def click_tab_golf_courses_tee_times(self):
        self.click(GolfCourseLocators.tab_golf_courses_tee_times)
        self.step("Click Tab - Golf Courses / Tee Times")

    def verify_unavailability_item(self, course_name: str, bay_type: str):
        self.expect_visible(GolfCourseLocators.unavailability_item_by_course_bay % (course_name, bay_type))
        self.step(f"Verify Unavailability Item: {course_name} ({bay_type})")

    def verify_unavailability_date(self, course_name: str, bay_type: str, date_range: str):
        self.expect_visible(GolfCourseLocators.unavailability_item_date % (course_name, bay_type, date_range))
        self.step(f"Verify Unavailability Date: {date_range}")

    def verify_unavailability_time(self, course_name: str, bay_type: str, time_range: str):
        self.expect_visible(GolfCourseLocators.unavailability_item_time % (course_name, bay_type, time_range))
        self.step(f"Verify Unavailability Time: {time_range}")

    def click_set_new_unavailability_in_modal(self):
        self.click(GolfCourseLocators.btn_set_new_unavailability_modal)
        self.step("Click Set New Unavailability (Modal Footer)")

    # ── Set New Unavailability modal ───────────────────────────────────────────

    def verify_set_unavailability_modal(self, timeout: int = 10_000):
        self.wait_visible(GolfCourseLocators.set_unavailability_modal_title, timeout)
        self.step("Verify Set New Unavailability Modal Opened")

    def select_unavailability_location(self, location: str):
        self.fill(GolfCourseLocators.set_unavailability_location_select, location)
        self.step(f"Select Unavailability Location: {location}")

    def set_unavailability_start_date(self, date: str):
        self.fill(GolfCourseLocators.set_unavailability_start_date, date)
        self.step(f"Set Unavailability Start Date: {date}")

    def set_unavailability_end_date(self, date: str):
        self.fill(GolfCourseLocators.set_unavailability_end_date, date)
        self.step(f"Set Unavailability End Date: {date}")

    def set_unavailability_start_time(self, hour: str, minute: str):
        self.fill(GolfCourseLocators.set_unavailability_time_start_hh, hour)
        self.fill(GolfCourseLocators.set_unavailability_time_start_mm, minute)
        self.step(f"Set Unavailability Start Time: {hour}:{minute}")

    def set_unavailability_end_time(self, hour: str, minute: str):
        self.fill(GolfCourseLocators.set_unavailability_time_end_hh, hour)
        self.fill(GolfCourseLocators.set_unavailability_time_end_mm, minute)
        self.step(f"Set Unavailability End Time: {hour}:{minute}")

    def fill_unavailability_message(self, message: str):
        self.fill(GolfCourseLocators.set_unavailability_message_textarea, message)
        self.step(f"Fill Unavailability Message: {message}")

    def click_save_unavailability(self):
        self.click(GolfCourseLocators.btn_save_unavailability)
        self.step("Click Save Unavailability")

    def click_cancel_unavailability(self):
        self.click(GolfCourseLocators.btn_cancel_unavailability)
        self.step("Click Cancel Unavailability")

    def verify_save_unavailability_disabled(self):
        self.expect_visible(GolfCourseLocators.btn_save_unavailability_disabled)
        self.step("Verify Save Unavailability Button is Disabled")

    # ══════════════════════════════════════════════════════════════════════════
    # Modify Golf Course — Sidebar navigation
    # ══════════════════════════════════════════════════════════════════════════

    def click_sidebar_golf_course_profile(self):
        self.click(GolfCourseLocators.sidebar_golf_course_profile)
        self.step("Click Sidebar - Golf Course Profile")

    def verify_sidebar_golf_course_profile_active(self):
        self.expect_visible(GolfCourseLocators.sidebar_golf_course_profile_active)
        self.step("Verify Golf Course Profile is Active in Sidebar")

    def click_sidebar_driving_range_menu(self):
        self.click(GolfCourseLocators.sidebar_driving_range_menu)
        self.step("Click Sidebar - Driving Range Menu")

    def click_sidebar_driving_range_photos(self):
        self.click(GolfCourseLocators.sidebar_driving_range_photos)
        self.step("Click Sidebar - Driving Range Photos")

    def click_sidebar_driving_range_settings(self):
        self.click(GolfCourseLocators.sidebar_driving_range_settings)
        self.step("Click Sidebar - Driving Range Settings")

    def click_sidebar_rentals_addons(self):
        self.click(GolfCourseLocators.sidebar_rentals_addons)
        self.step("Click Sidebar - Rentals & Add-ons")

    def click_sidebar_tee_time_menu(self):
        self.click(GolfCourseLocators.sidebar_tee_time_menu)
        self.step("Click Sidebar - Tee Time Menu")

    def click_sidebar_tee_time_profile(self):
        self.click(GolfCourseLocators.sidebar_tee_time_profile)
        self.step("Click Sidebar - Tee Time Profile")

    def click_sidebar_tee_time_settings(self):
        self.click(GolfCourseLocators.sidebar_tee_time_settings)
        self.step("Click Sidebar - Tee Time Settings")

    # ══════════════════════════════════════════════════════════════════════════
    # Golf Course Profile
    # ══════════════════════════════════════════════════════════════════════════

    def verify_gc_profile_loaded(self, timeout: int = 15_000):
        self.wait_visible(GolfCourseLocators.gc_profile_title, timeout)
        self.step("Verify Golf Course Profile Page Loaded")

    def fill_gc_name(self, name: str):
        self.fill(GolfCourseLocators.gc_profile_name_input, name)
        self.step(f"Fill Golf Course Name: {name}")

    def toggle_driving_range_service(self):
        self.click(GolfCourseLocators.gc_profile_driving_range_toggle)
        self.step("Toggle Driving Range Service")

    def toggle_show_driving_range(self):
        self.click(GolfCourseLocators.gc_profile_show_driving_range_toggle)
        self.step("Toggle Show Driving Range on App")

    def toggle_tee_time_service(self):
        self.click(GolfCourseLocators.gc_profile_tee_time_toggle)
        self.step("Toggle Tee Time Service")

    def toggle_show_tee_time(self):
        self.click(GolfCourseLocators.gc_profile_show_tee_time_toggle)
        self.step("Toggle Show Golf Course on App")

    def toggle_virtual_tag(self):
        self.click(GolfCourseLocators.gc_profile_virtual_tag_toggle)
        self.step("Toggle Virtual Tag")

    def select_timezone(self, timezone: str):
        self.page.locator(GolfCourseLocators.gc_profile_timezone_select).first.select_option(label=timezone)
        self.step(f"Select Timezone: {timezone}")

    def click_add_location(self):
        self.click(GolfCourseLocators.gc_profile_add_location_btn)
        self.step("Click Add Location")

    # ── Online status ──────────────────────────────────────────────────────────

    def select_online_status(self, status: str):
        self.click(GolfCourseLocators.online_status_select)
        self.click(GolfCourseLocators.online_status_option % status)
        self.step(f"Select Online Status: {status}")

    def verify_online_status_selected(self, status: str):
        self.expect_visible(GolfCourseLocators.online_status_selected_value % status)
        self.step(f"Verify Online Status Selected: {status}")

    # ── Root accounts ──────────────────────────────────────────────────────────

    def click_add_root_account(self):
        self.click(GolfCourseLocators.root_accounts_add_btn)
        self.step("Click Add Root Account")

    def fill_root_account_first_name(self, first_name: str):
        self.fill(GolfCourseLocators.root_account_first_name_input, first_name)
        self.step(f"Fill Root Account First Name: {first_name}")

    def fill_root_account_last_name(self, last_name: str):
        self.fill(GolfCourseLocators.root_account_last_name_input, last_name)
        self.step(f"Fill Root Account Last Name: {last_name}")

    def fill_root_account_email(self, email: str):
        self.fill(GolfCourseLocators.root_account_email_input, email)
        self.step(f"Fill Root Account Email: {email}")

    def fill_root_account_password(self, password: str):
        self.fill(GolfCourseLocators.root_account_password_input, password)
        self.step("Fill Root Account Password")

    def click_delete_root_account(self, index: int = 0):
        self.click(GolfCourseLocators.root_account_delete_btn_by_index % index)
        self.step(f"Click Delete Root Account (index {index})")

    # ══════════════════════════════════════════════════════════════════════════
    # Edit Location modal
    # ══════════════════════════════════════════════════════════════════════════

    def verify_edit_location_modal(self, timeout: int = 10_000):
        self.wait_visible(GolfCourseLocators.edit_location_modal_title, timeout)
        self.step("Verify Edit Location Modal Opened")

    def close_edit_location_modal(self):
        self.click(GolfCourseLocators.edit_location_close_btn)
        self.step("Close Edit Location Modal")

    def search_location(self, address: str):
        self.fill(GolfCourseLocators.edit_location_search_input, address)
        self.step(f"Search Location: {address}")

    def select_location_option(self, option_text: str):
        self.click(GolfCourseLocators.edit_location_search_option % option_text)
        self.step(f"Select Location Option: {option_text}")

    def click_confirm_location_pin(self):
        self.click(GolfCourseLocators.edit_location_confirm_btn)
        self.step("Click Confirm Location Pin")

    def click_cancel_location(self):
        self.click(GolfCourseLocators.edit_location_cancel_btn)
        self.step("Click Cancel Location")

    def verify_confirm_location_disabled(self):
        self.expect_visible(GolfCourseLocators.edit_location_confirm_btn_disabled)
        self.step("Verify Confirm Location Pin Button is Disabled")

    # ── Address fields ─────────────────────────────────────────────────────────

    def fill_street(self, street: str):
        self.fill(GolfCourseLocators.location_street_input, street)
        self.step(f"Fill Street: {street}")

    def select_city(self, city: str):
        self.fill(GolfCourseLocators.location_city_select, city)
        self.click(GolfCourseLocators.location_select_option % city)
        self.step(f"Select City: {city}")

    def fill_zip_code(self, zip_code: str):
        self.fill(GolfCourseLocators.location_zip_code_input, zip_code)
        self.step(f"Fill Zip Code: {zip_code}")

    def click_finish_save_location(self):
        self.click(GolfCourseLocators.location_finish_save_btn)
        self.step("Click Finish and Save Location")

    def click_location_previous(self):
        self.click(GolfCourseLocators.location_previous_btn)
        self.step("Click Previous (Location)")

    # ══════════════════════════════════════════════════════════════════════════
    # Driving Range Settings
    # ══════════════════════════════════════════════════════════════════════════

    # ── About section ──────────────────────────────────────────────────────────

    def verify_about_dr_section(self):
        self.expect_visible(GolfCourseLocators.about_dr_title)
        self.step("Verify About Driving Range Section Visible")

    def fill_about_dr(self, text: str):
        self.click(GolfCourseLocators.about_dr_editor)
        self.fill(GolfCourseLocators.about_dr_editor, text)
        self.step("Fill About Driving Range Description")

    # ── Photos ─────────────────────────────────────────────────────────────────

    def verify_dr_photos_section(self):
        self.expect_visible(GolfCourseLocators.dr_photos_title)
        self.step("Verify Driving Range Photos Section Visible")

    def upload_dr_cover_photo(self, file_path: str):
        self.upload_file(GolfCourseLocators.dr_cover_photo_input, file_path)
        self.step("Upload Driving Range Cover Photo")

    def upload_dr_photo(self, slot_id: str, file_path: str):
        self.upload_file(GolfCourseLocators.dr_photo_upload_input % slot_id, file_path)
        self.step(f"Upload Driving Range Photo (slot: {slot_id})")

    # ── Keywords ───────────────────────────────────────────────────────────────

    def add_dr_keyword(self, keyword: str):
        self.fill(GolfCourseLocators.dr_keywords_input, keyword)
        self.press_enter(GolfCourseLocators.dr_keywords_input)
        self.step(f"Add Driving Range Keyword: {keyword}")

    # ── Bay settings ───────────────────────────────────────────────────────────

    def select_bay_settings(self, option: str):
        self.click(GolfCourseLocators.bay_settings_select)
        self.click(GolfCourseLocators.bay_settings_option % option)
        self.step(f"Select Bay Settings: {option}")

    def verify_bay_settings_selected(self, option: str):
        self.expect_visible(GolfCourseLocators.bay_settings_selected_value % option)
        self.step(f"Verify Bay Settings Selected: {option}")

    def toggle_bay_profile(self):
        self.click(GolfCourseLocators.bay_profile_toggle)
        self.step("Toggle Bay Profile")

    # ── Time & slots ───────────────────────────────────────────────────────────

    def set_operational_time_start(self, time: str):
        self.fill(GolfCourseLocators.dr_operational_time_start, time)
        self.step(f"Set Operational Time Start: {time}")

    def set_operational_time_end(self, time: str):
        self.fill(GolfCourseLocators.dr_operational_time_end, time)
        self.step(f"Set Operational Time End: {time}")

    def fill_time_interval(self, interval: str):
        self.fill(GolfCourseLocators.dr_time_interval_input, interval)
        self.step(f"Fill Time Interval: {interval}")

    def fill_number_of_bays(self, count: str):
        self.fill(GolfCourseLocators.dr_number_of_bays_input, count)
        self.step(f"Fill Number of Bays: {count}")

    # ── Published rate ─────────────────────────────────────────────────────────

    def select_pricing_type(self, pricing_type: str):
        self.click(GolfCourseLocators.dr_pricing_type_select)
        self.click(GolfCourseLocators.pricing_type_option % pricing_type)
        self.step(f"Select Pricing Type: {pricing_type}")

    def verify_pricing_type_selected(self, pricing_type: str):
        self.expect_visible(GolfCourseLocators.dr_pricing_type_selected_value % pricing_type)
        self.step(f"Verify Pricing Type: {pricing_type}")

    def toggle_pricing_schemes(self):
        self.click(GolfCourseLocators.dr_enable_pricing_schemes_toggle)
        self.step("Toggle Enable Pricing Schemes")

    # ── Ball set ───────────────────────────────────────────────────────────────

    def fill_ball_set_title(self, value: str):
        self.fill(GolfCourseLocators.ball_set_title_value_input, value)
        self.step(f"Fill Ball Set Title Value: {value}")

    def fill_ball_set_amount(self, amount: str):
        self.fill(GolfCourseLocators.ball_set_amount_input, amount)
        self.step(f"Fill Ball Set Amount: {amount}")

    def click_add_ball_set(self):
        self.click(GolfCourseLocators.ball_set_add_btn)
        self.step("Click Add Another Ball Set")

    def click_delete_ball_set(self):
        self.click(GolfCourseLocators.ball_set_delete_btn)
        self.step("Click Delete Ball Set")

    def fill_minimum_ball_amount(self, amount: str):
        self.fill(GolfCourseLocators.dr_minimum_ball_amount_input, amount)
        self.step(f"Fill Minimum Ball Amount: {amount}")

    def fill_maximum_ball_amount(self, amount: str):
        self.fill(GolfCourseLocators.dr_maximum_ball_amount_input, amount)
        self.step(f"Fill Maximum Ball Amount: {amount}")

    # ── Time-based rate ────────────────────────────────────────────────────────

    def fill_time_based_amount(self, amount: str):
        self.fill(GolfCourseLocators.time_based_amount_input, amount)
        self.step(f"Fill Time Based Amount: {amount}")

    def click_add_time_set(self):
        self.click(GolfCourseLocators.time_based_add_btn)
        self.step("Click Add Another Time Set")

    def click_delete_time_set(self):
        self.click(GolfCourseLocators.time_based_delete_btn)
        self.step("Click Delete Time Set")

    # ── Pricing scheme tabs ────────────────────────────────────────────────────

    def click_add_pricing_scheme(self):
        self.click(GolfCourseLocators.pricing_scheme_add_new_btn)
        self.step("Click Add New Pricing Scheme")

    def fill_pricing_scheme_name(self, name: str):
        self.fill(GolfCourseLocators.pricing_scheme_name_input, name)
        self.step(f"Fill Pricing Scheme Name: {name}")

    def set_pricing_scheme_time_start(self, time: str):
        self.fill(GolfCourseLocators.pricing_scheme_time_start, time)
        self.step(f"Set Pricing Scheme Time Start: {time}")

    def set_pricing_scheme_time_end(self, time: str):
        self.fill(GolfCourseLocators.pricing_scheme_time_end, time)
        self.step(f"Set Pricing Scheme Time End: {time}")

    def toggle_pricing_scheme_day(self, day: str):
        self.click(GolfCourseLocators.pricing_scheme_day_by_value % day)
        self.step(f"Toggle Pricing Scheme Day: {day}")

    def click_remove_pricing_scheme(self):
        self.click(GolfCourseLocators.pricing_scheme_remove_btn)
        self.step("Click Remove Pricing Scheme")

    # ── Advanced settings ──────────────────────────────────────────────────────

    def toggle_bay_limit(self):
        self.click(GolfCourseLocators.advanced_bay_limit_toggle)
        self.step("Toggle Bay Limit")

    def fill_bay_limit_value(self, value: str):
        self.fill(GolfCourseLocators.advanced_bay_limit_value_input, value)
        self.step(f"Fill Bay Limit Value: {value}")

    def toggle_earliest_booking(self):
        self.click(GolfCourseLocators.advanced_earliest_booking_toggle)
        self.step("Toggle Earliest Booking Time")

    def fill_earliest_booking_days(self, days: str):
        self.fill(GolfCourseLocators.advanced_earliest_booking_days_input, days)
        self.step(f"Fill Earliest Booking Days: {days}")

    def toggle_booking_limit(self):
        self.click(GolfCourseLocators.advanced_booking_limit_toggle)
        self.step("Toggle Number of Bookings Limit")

    def fill_booking_limit_value(self, value: str):
        self.fill(GolfCourseLocators.advanced_booking_limit_value_input, value)
        self.step(f"Fill Booking Limit Value: {value}")

    def toggle_agree_terms(self):
        self.click(GolfCourseLocators.advanced_agree_terms_toggle)
        self.step("Toggle Agree Terms & Conditions Checkbox")

    # ── Terms & conditions ─────────────────────────────────────────────────────

    def verify_dr_terms_section(self):
        self.expect_visible(GolfCourseLocators.dr_terms_title)
        self.step("Verify Driving Range Terms & Conditions Section")

    def fill_dr_terms(self, text: str):
        self.click(GolfCourseLocators.dr_terms_editor)
        self.fill(GolfCourseLocators.dr_terms_editor, text)
        self.step("Fill Driving Range Terms & Conditions")

    # ── Post-payment disclaimer ────────────────────────────────────────────────

    def toggle_post_payment_disclaimer(self):
        self.click(GolfCourseLocators.dr_post_payment_toggle)
        self.step("Toggle Post-Payment Disclaimer")

    def fill_post_payment_disclaimer(self, text: str):
        self.fill(GolfCourseLocators.dr_post_payment_disclaimer_textarea, text)
        self.step("Fill Post-Payment Disclaimer")

    # ── Cancellations & reschedules ────────────────────────────────────────────

    def toggle_allow_cancellation(self):
        self.click(GolfCourseLocators.dr_allow_cancellation_toggle)
        self.step("Toggle Allow Cancellation")

    def fill_refund_percentage(self, percentage: str):
        self.fill(GolfCourseLocators.dr_refund_percentage_input, percentage)
        self.step(f"Fill Refund Percentage: {percentage}")

    def click_add_cancellation_condition(self):
        self.click(GolfCourseLocators.dr_add_cancellation_condition_btn)
        self.step("Click Add Another Cancellation Condition")

    def fill_cancel_condition_duration(self, duration: str):
        self.fill(GolfCourseLocators.cancel_condition_duration_input, duration)
        self.step(f"Fill Cancellation Condition Duration: {duration}")

    def fill_cancel_condition_refund(self, refund: str):
        self.fill(GolfCourseLocators.cancel_condition_refund_input, refund)
        self.step(f"Fill Cancellation Refund: {refund}")

    def click_delete_cancellation_condition(self):
        self.click(GolfCourseLocators.cancel_condition_delete_btn)
        self.step("Click Delete Cancellation Condition")

    def toggle_allow_reschedule(self):
        self.click(GolfCourseLocators.dr_allow_reschedule_toggle)
        self.step("Toggle Allow Reschedule")

    def select_reschedule_status(self, status: str):
        self.click(GolfCourseLocators.dr_reschedule_status_select)
        self.click(GolfCourseLocators.reschedule_status_option % status)
        self.step(f"Select Reschedule Status: {status}")

    def fill_reschedule_charge(self, charge: str):
        self.fill(GolfCourseLocators.dr_reschedule_charge_input, charge)
        self.step(f"Fill Reschedule Charge: {charge}")

    def click_add_reschedule_condition(self):
        self.click(GolfCourseLocators.dr_add_reschedule_condition_btn)
        self.step("Click Add Another Reschedule Condition")

    def fill_reschedule_condition_duration(self, duration: str):
        self.fill(GolfCourseLocators.reschedule_condition_duration_input, duration)
        self.step(f"Fill Reschedule Condition Duration: {duration}")

    def click_delete_reschedule_condition(self):
        self.click(GolfCourseLocators.reschedule_condition_delete_btn)
        self.step("Click Delete Reschedule Condition")

    # ══════════════════════════════════════════════════════════════════════════
    # Rentals & Add-ons
    # ══════════════════════════════════════════════════════════════════════════

    def verify_rentals_addons_section(self):
        self.expect_visible(GolfCourseLocators.rentals_addons_title)
        self.step("Verify Rentals & Add-ons Section Visible")

    def fill_rental_name(self, name: str):
        self.fill(GolfCourseLocators.rentals_addons_name_input, name)
        self.step(f"Fill Rental Name: {name}")

    def fill_rental_amount(self, amount: str):
        self.fill(GolfCourseLocators.rentals_addons_amount_input, amount)
        self.step(f"Fill Rental Amount: {amount}")

    def click_add_rental(self):
        self.click(GolfCourseLocators.rentals_addons_add_btn)
        self.step("Click Add Another Rental & Add-on")

    def click_delete_rental(self):
        self.click(GolfCourseLocators.rentals_addons_delete_btn)
        self.step("Click Delete Rental")

    # ══════════════════════════════════════════════════════════════════════════
    # Bay Profile
    # ══════════════════════════════════════════════════════════════════════════

    def fill_bay_description(self, text: str):
        self.click(GolfCourseLocators.bay_profile_description_editor)
        self.fill(GolfCourseLocators.bay_profile_description_editor, text)
        self.step("Fill Bay Description")

    def upload_bay_photo(self, index: str, file_path: str):
        self.upload_file(GolfCourseLocators.bay_profile_photo_upload_input % index, file_path)
        self.step(f"Upload Bay Photo (index: {index})")

    # ══════════════════════════════════════════════════════════════════════════
    # Tee Time Profile
    # ══════════════════════════════════════════════════════════════════════════

    def verify_about_tt_section(self):
        self.expect_visible(GolfCourseLocators.about_tt_title)
        self.step("Verify About Tee Time Section Visible")

    def upload_tt_cover_photo(self, file_path: str):
        self.upload_file(GolfCourseLocators.tt_cover_photo_input, file_path)
        self.step("Upload Tee Time Cover Photo")

    def upload_tt_photo(self, nth: str, file_path: str):
        self.upload_file(GolfCourseLocators.tt_photo_upload_input_nth % nth, file_path)
        self.step(f"Upload Tee Time Photo (nth: {nth})")

    # ── Amenities ──────────────────────────────────────────────────────────────

    def verify_amenities_section(self):
        self.expect_visible(GolfCourseLocators.amenities_title)
        self.step("Verify Amenities Section Visible")

    def toggle_amenity(self, amenity_name: str):
        self.click(GolfCourseLocators.amenity_checkbox % amenity_name)
        self.step(f"Toggle Amenity: {amenity_name}")

    # ── More information ───────────────────────────────────────────────────────

    def verify_more_info_section(self):
        self.expect_visible(GolfCourseLocators.more_info_title)
        self.step("Verify More Information Section Visible")

    def fill_number_of_holes(self, value: str):
        self.fill(GolfCourseLocators.more_info_number_of_holes_input, value)
        self.step(f"Fill Number of Holes: {value}")

    def fill_par(self, value: str):
        self.fill(GolfCourseLocators.more_info_par_input, value)
        self.step(f"Fill Par: {value}")

    def fill_length(self, value: str):
        self.fill(GolfCourseLocators.more_info_length_input, value)
        self.step(f"Fill Length (metres): {value}")

    def fill_established_year(self, year: str):
        self.fill(GolfCourseLocators.more_info_established_year_input, year)
        self.step(f"Fill Established Year: {year}")

    def fill_course_type(self, course_type: str):
        self.fill(GolfCourseLocators.more_info_course_type_input, course_type)
        self.step(f"Fill Course Type: {course_type}")

    def fill_grass_type(self, grass_type: str):
        self.fill(GolfCourseLocators.more_info_grass_type_input, grass_type)
        self.step(f"Fill Grass Type: {grass_type}")

    def fill_designer(self, designer: str):
        self.fill(GolfCourseLocators.more_info_designer_input, designer)
        self.step(f"Fill Designer: {designer}")

    # ── Golf course terms & keywords ───────────────────────────────────────────

    def verify_gc_terms_section(self):
        self.expect_visible(GolfCourseLocators.gc_terms_title)
        self.step("Verify Golf Course Terms & Conditions Section")

    def add_gc_keyword(self, keyword: str):
        self.fill(GolfCourseLocators.gc_keywords_input, keyword)
        self.press_enter(GolfCourseLocators.gc_keywords_input)
        self.step(f"Add Golf Course Keyword: {keyword}")

    # ══════════════════════════════════════════════════════════════════════════
    # Tee Time Settings
    # ══════════════════════════════════════════════════════════════════════════

    def set_tt_daytime_start(self, hour: str, minute: str):
        self.fill(GolfCourseLocators.tt_daytime_start_hh, hour)
        self.fill(GolfCourseLocators.tt_daytime_start_mm, minute)
        self.step(f"Set Tee Time Daytime Start: {hour}:{minute}")

    def set_tt_daytime_end(self, hour: str, minute: str):
        self.fill(GolfCourseLocators.tt_daytime_end_hh, hour)
        self.fill(GolfCourseLocators.tt_daytime_end_mm, minute)
        self.step(f"Set Tee Time Daytime End: {hour}:{minute}")

    def fill_tt_daytime_interval(self, interval: str):
        self.fill(GolfCourseLocators.tt_daytime_interval_input, interval)
        self.step(f"Fill Tee Time Daytime Interval: {interval}")

    def toggle_night_golf(self):
        self.click(GolfCourseLocators.tt_enable_night_golf_toggle)
        self.step("Toggle Enable Night Golf Session")

    def set_tt_nighttime_start(self, hour: str, minute: str):
        self.fill(GolfCourseLocators.tt_nighttime_start_hh, hour)
        self.fill(GolfCourseLocators.tt_nighttime_start_mm, minute)
        self.step(f"Set Tee Time Nighttime Start: {hour}:{minute}")

    def set_tt_nighttime_end(self, hour: str, minute: str):
        self.fill(GolfCourseLocators.tt_nighttime_end_hh, hour)
        self.fill(GolfCourseLocators.tt_nighttime_end_mm, minute)
        self.step(f"Set Tee Time Nighttime End: {hour}:{minute}")

    def fill_tt_nighttime_interval(self, interval: str):
        self.fill(GolfCourseLocators.tt_nighttime_interval_input, interval)
        self.step(f"Fill Tee Time Nighttime Interval: {interval}")

    def toggle_tt_earliest_booking(self):
        self.click(GolfCourseLocators.tt_earliest_booking_toggle)
        self.step("Toggle Tee Time Earliest Booking Time")

    def fill_tt_players_must_book(self, value: str):
        self.fill(GolfCourseLocators.tt_players_must_book_input, value)
        self.step(f"Fill Players Must Book Latest: {value}")

    def toggle_tt_min_players(self):
        self.click(GolfCourseLocators.tt_min_players_toggle)
        self.step("Toggle Minimum Players for Booking")

    def click_add_min_players_condition(self):
        self.click(GolfCourseLocators.tt_add_min_players_condition_btn)
        self.step("Click Add Minimum Players Condition")

    def toggle_tt_post_payment_disclaimer(self):
        self.click(GolfCourseLocators.tt_post_payment_toggle)
        self.step("Toggle Tee Time Post-Payment Disclaimer")

    def fill_tt_post_payment_disclaimer(self, text: str):
        self.fill(GolfCourseLocators.tt_post_payment_disclaimer_textarea, text)
        self.step("Fill Tee Time Post-Payment Disclaimer")

    # ══════════════════════════════════════════════════════════════════════════
    # Add New Golf Course — header actions
    # ══════════════════════════════════════════════════════════════════════════

    def verify_add_gc_header(self, timeout: int = 10_000):
        self.wait_visible(GolfCourseLocators.add_gc_header_title, timeout)
        self.step("Verify Add New Golf Course Form Opened")

    def click_add_gc_continue(self):
        self.click(GolfCourseLocators.add_gc_header_continue_btn)
        self.step("Click Continue (Add Golf Course)")

    def click_add_gc_previous(self):
        self.click(GolfCourseLocators.add_gc_header_previous_btn)
        self.step("Click Previous (Add Golf Course)")

    def click_add_gc_finish_save(self):
        self.click(GolfCourseLocators.add_gc_header_finish_save_btn)
        self.step("Click Finish & Save Golf Course")

    def click_add_gc_close(self):
        self.click(GolfCourseLocators.add_gc_header_close_btn)
        self.step("Click Close (Add Golf Course)")
