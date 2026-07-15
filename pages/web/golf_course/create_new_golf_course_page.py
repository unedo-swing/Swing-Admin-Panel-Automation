from pages.web.base_page import BasePage
from locators.web.golf_course.create_new_golf_course_locators import CreateNewGolfCourseLocators as L


class CreateNewGolfCoursePage(BasePage):
    """Add new golf course — the full multi-section wizard.

    Repetitive families (days, amenities, included-in-price) are driven by a
    single parameterised method using the locators' generic `_by_text` variants.
    """

    # ══════════════════════════════════════════════════════════════════════════
    # Header / navigation
    # ══════════════════════════════════════════════════════════════════════════

    def verify_loaded(self, timeout: int = 15_000):
        self.wait_visible(L.add_new_golf_course_title, timeout)
        self.step("Verify Add New Golf Course Form Opened")

    def close_menu(self):
        self.click(L.close_menu_btn)
        self.step("Click Close Menu")

    def click_previous(self):
        self.click(L.previous_btn)
        self.step("Click Previous")

    def click_continue(self):
        self.click(L.continue_btn)
        self.step("Click Continue")

    # ── Sidebar navigation ───────────────────────────────────────────────────────

    def nav_golf_course_profile(self):
        self.click(L.golf_course_profile_nav_btn)
        self.step("Nav - Golf course profile")

    def expand_driving_range_section(self):
        self.click(L.driving_range_section_toggle)
        self.step("Expand Driving range section")

    def expand_tee_time_section(self):
        self.click(L.tee_time_section_toggle)
        self.step("Expand Tee time section")

    def nav_driving_range_photos(self):
        self.click(L.driving_range_photos_btn)
        self.step("Nav - Driving range photos")

    def nav_driving_range_settings(self):
        self.click(L.driving_range_settings_btn)
        self.step("Nav - Driving range settings")

    def nav_rentals_addons(self):
        self.click(L.rentals_addons_btn)
        self.step("Nav - Rentals & add-ons")

    def nav_tee_time_profile(self):
        self.click(L.tee_time_profile_btn)
        self.step("Nav - Tee time profile")

    def nav_tee_time_settings(self):
        self.click(L.tee_time_settings_btn)
        self.step("Nav - Tee time settings")

    def nav_tee_time_addons(self):
        self.click(L.tee_time_addons_btn)
        self.step("Nav - Tee time add-ons")

    # ══════════════════════════════════════════════════════════════════════════
    # Golf course profile
    # ══════════════════════════════════════════════════════════════════════════

    def verify_profile_heading(self):
        self.expect_visible(L.golf_course_profile_heading)
        self.step("Verify Golf course profile heading")

    def fill_course_name(self, name: str):
        self.fill(L.golf_course_name_input, name)
        self.step(f"Fill Golf Course Name: {name}")

    def toggle_driving_range_service(self):
        self.click(L.driving_range_service_toggle)
        self.step("Toggle Driving Range Service")

    def toggle_show_driving_range(self):
        self.click(L.show_driving_range_toggle)
        self.step("Toggle Show Driving Range on App")

    def toggle_tee_time_service(self):
        self.click(L.tee_time_service_toggle)
        self.step("Toggle Tee Time Service")

    def toggle_show_golf_course(self):
        self.click(L.show_golf_course_toggle)
        self.step("Toggle Show Golf Course on App")

    def toggle_virtual_tag(self):
        self.click(L.virtual_tag_toggle)
        self.step("Toggle Virtual Tag")

    def select_timezone(self, value: str):
        self.page.locator(L.timezone_select).first.select_option(value=value)
        self.step(f"Select Timezone: {value}")

    # ── Location & address ───────────────────────────────────────────────────────

    def click_add_location(self):
        self.click(L.add_location_btn)
        self.step("Click Add Location")

    def verify_edit_location_modal(self, timeout: int = 10_000):
        self.wait_visible(L.edit_location_modal_title, timeout)
        self.step("Verify Edit Location Modal Opened")

    def close_edit_location_modal(self):
        self.click(L.edit_location_modal_close_btn)
        self.step("Close Edit Location Modal")

    def search_location(self, address: str):
        self.fill(L.location_search_input, address)
        self.press_enter()
        self.step(f"Search Location: {address}")

    def click_confirm_location_pin(self):
        self.click(L.confirm_location_pin_btn)
        self.step("Click Confirm Location Pin")

    def click_cancel_location(self):
        self.click(L.edit_location_cancel_btn)
        self.step("Click Cancel Location")

    def fill_street(self, street: str):
        self.fill(L.street_input, street)
        self.step(f"Fill Street: {street}")

    def select_city(self, city: str):
        self.fill(L.city_select_search_input, city)
        self.press_enter(L.city_select_search_input)
        self.step(f"Select City: {city}")

    def select_state(self, state: str):
        self.fill(L.state_select_search_input, state)
        self.press_enter(L.state_select_search_input)
        self.step(f"Select State: {state}")

    def fill_zip_code(self, zip_code: str):
        self.fill(L.zip_code_input, zip_code)
        self.step(f"Fill Zip Code: {zip_code}")

    def select_country(self, country: str):
        self.fill(L.country_select_search_input, country)
        self.press_enter(L.country_select_search_input)
        self.step(f"Select Country: {country}")

    def get_country_value(self) -> str:
        value = self.get_text(L.country_selected_value)
        self.step("Read Country Value")
        return value

    def click_address_previous(self):
        self.click(L.address_form_previous_btn)
        self.step("Click Previous (Address)")

    def click_finish_save_location(self):
        self.click(L.finish_and_save_location_btn)
        self.step("Click Finish and Save Location")

    # ── Online status ────────────────────────────────────────────────────────────

    def select_online_status(self, status: str):
        self.fill(L.online_status_search_input, status)
        self.press_enter(L.online_status_search_input)
        self.step(f"Select Online Status: {status}")

    def get_online_status(self) -> str:
        value = self.get_text(L.online_status_selected_value)
        self.step("Read Online Status Value")
        return value

    # ── Root accounts ────────────────────────────────────────────────────────────

    def click_add_root_account(self):
        self.click(L.add_root_account_btn)
        self.step("Click Add Root Account")

    def fill_root_account_first_name(self, first_name: str, index: int = 1):
        self.fill(L.root_account_first_name_by_index % index, first_name)
        self.step(f"Fill Root Account #{index} First Name: {first_name}")

    def fill_root_account_last_name(self, last_name: str, index: int = 1):
        self.fill(L.root_account_last_name_by_index % index, last_name)
        self.step(f"Fill Root Account #{index} Last Name: {last_name}")

    def fill_root_account_email(self, email: str, index: int = 1):
        self.fill(L.root_account_email_by_index % index, email)
        self.step(f"Fill Root Account #{index} Email: {email}")

    def fill_root_account_password(self, password: str, index: int = 1):
        self.fill(L.root_account_password_by_index % index, password)
        self.step(f"Fill Root Account #{index} Password")

    def show_root_account_password(self, index: int = 1):
        self.click(L.root_account_show_password_btn_by_index % index)
        self.step(f"Show Root Account #{index} Password")

    def delete_root_account(self, id_index: int = 0):
        self.click(L.root_account_delete_btn_by_id_index % id_index)
        self.step(f"Delete Root Account (id index {id_index})")

    # ══════════════════════════════════════════════════════════════════════════
    # Driving range photos
    # ══════════════════════════════════════════════════════════════════════════

    def fill_about_driving_range(self, text: str):
        self.click(L.driving_range_about_editor_content)
        self.fill(L.driving_range_about_editor_content, text)
        self.step("Fill About Driving Range")
        
    def upload_cover_photo(self, file_path: str):
        self.upload_file(L.dr_cover_photo_file_input, file_path)
        self.step("Upload Driving Range Cover Photo")

    def upload_photo_slot(self,file_paths: str):
        for index, file_path in enumerate(file_paths.split(",")):
            self.upload_file(L.photo_slot_file_input_by_index % index, file_path)
        self.step(f"Upload Photo Slot: {index}")

    # ── Keywords ─────────────────────────────────────────────────────────────────

    def add_keyword_driving_range(self, keyword: str):
        self.fill(L.tags_input, keyword)
        self.press_enter(L.tags_input)
        self.step(f"Add Driving Range Keyword: {keyword}")

    # ══════════════════════════════════════════════════════════════════════════
    # Driving range settings — bay
    # ══════════════════════════════════════════════════════════════════════════

    def select_bay_settings(self, option: str):
        self.fill(L.bay_settings_search_input, option)
        self.press_enter(L.bay_settings_search_input)
        self.step(f"Select Bay Settings: {option}")

    # ── Bay types (when bay settings = "Multiple") ───────────────────────────────

    def verify_multiple_bay_types(self):
        self.expect_visible(L.bay_settings_helper_text)
        self.step("Verify 'Driving range has multiple bay types'")

    def verify_bay_type_tabs(self):
        self.expect_visible(L.bay_type_tabs_container)
        self.step("Verify Bay Type Tabs Container")

    def click_add_new_bay_type(self):
        self.click(L.add_new_bay_type_btn)
        self.step("Click Add New Bay Type")

    def select_bay_type_tab(self, name: str):
        self.click(L.bay_type_tab_by_text % name)
        self.step(f"Select Bay Type Tab: {name}")

    def select_bay_type_tab_by_index(self, index: int):
        self.click(L.bay_type_tab_by_id_index % index)
        self.step(f"Select Bay Type Tab #{index}")

    def fill_bay_type_name(self, name: str):
        self.fill(L.bay_type_name_input_scoped, name)
        self.step(f"Fill Bay Type Name: {name}")

    def verify_default_bay_type(self):
        self.expect_visible(L.bay_type_name_input)
        self.step("Verify Default 'New bay type' Present")

    def remove_bay_type(self):
        self.click(L.remove_bay_type_btn)
        self.step("Remove Bay Type")

    def toggle_bay_profile(self):
        self.click(L.enable_bay_profile_toggle)
        self.step("Toggle Bay Profile")

    def fill_bay_description(self, text: str):
        self.click(L.bay_description_editor_content)
        self.fill(L.bay_description_editor_content, text)
        self.step("Fill Bay Description")

    def upload_bay_photo(self, index: str, file_path: str):
        self.upload_file(L.bay_photo_slot_file_input_by_index % index, file_path)
        self.step(f"Upload Bay Photo: {index}")

    # ── Time & slots ─────────────────────────────────────────────────────────────

    def set_operational_time_start(self, time: str):
        self.fill(L.operational_time_start_input, time)
        self.step(f"Set Operational Time Start: {time}")

    def set_operational_time_end(self, time: str):
        self.fill(L.operational_time_end_input, time)
        self.step(f"Set Operational Time End: {time}")

    def fill_time_interval(self, interval: str):
        self.fill(L.time_interval_input, interval)
        self.step(f"Fill Time Interval: {interval}")

    def fill_number_of_bays(self, count: str):
        self.fill(L.number_of_bay_input, count)
        self.step(f"Fill Number of Bays: {count}")

    # ── Published rate ───────────────────────────────────────────────────────────

    def select_pricing_type(self, pricing_type: str):
        self.fill(L.pricing_type_search_input, pricing_type)
        self.press_enter(L.pricing_type_search_input)
        self.step(f"Select Pricing Type: {pricing_type}")

    def get_pricing_type(self) -> str:
        value = self.get_text(L.pricing_type_selected_value)
        self.step("Read Pricing Type Value")
        return value

    def toggle_pricing_schemes(self):
        self.click(L.enable_pricing_schemes_toggle)
        self.step("Toggle Enable Pricing Schemes")

    def open_pricing_scheme_dropdown(self):
        self.click(L.pricing_scheme_dropdown_trigger)
        self.step("Open Pricing Scheme Dropdown")

    def click_add_pricing_scheme(self):
        self.click(L.add_new_pricing_scheme_btn)
        self.step("Click Add New Pricing Scheme")

    def fill_pricing_scheme_name(self, name: str):
        self.fill(L.pricing_scheme_name_input, name)
        self.step(f"Fill Pricing Scheme Name: {name}")

    def click_remove_pricing_scheme(self):
        self.click(L.remove_pricing_scheme_btn)
        self.step("Click Remove Pricing Scheme")

    def set_scheme_time_start(self, time: str):
        self.fill(L.scheme_time_start_input, time)
        self.step(f"Set Scheme Time Start: {time}")

    def set_scheme_time_end(self, time: str):
        self.fill(L.scheme_time_end_input, time)
        self.step(f"Set Scheme Time End: {time}")

    def toggle_scheme_day(self, day: str):
        """day = MONDAY, TUESDAY, … (uppercase, matches the checkbox @value)."""
        self.click(L.day_checkbox_by_value % day)
        self.step(f"Toggle Pricing Scheme Day: {day}")

    # ── Ball set ─────────────────────────────────────────────────────────────────

    def fill_ball_set_amount(self, value: str, index: int = 1):
        self.fill(L.ball_set_amount_by_index % index, value)
        self.step(f"Fill Ball Set #{index} Amount: {value}")

    def fill_ball_set_price(self, price: str, index: int = 1):
        self.fill(L.ball_set_price_by_index % index, price)
        self.step(f"Fill Ball Set #{index} Price: {price}")

    def delete_ball_set(self, index: int = 1):
        self.click(L.ball_set_delete_btn_by_index % index)
        self.step(f"Delete Ball Set #{index}")

    def click_add_ball_set(self):
        self.click(L.add_another_ball_set_btn)
        self.step("Click Add Another Ball Set")

    def fill_minimum_ball_amount(self, amount: str):
        self.fill(L.minimum_ball_amount_input, amount)
        self.step(f"Fill Minimum Ball Amount: {amount}")

    def fill_maximum_ball_amount(self, amount: str):
        self.fill(L.maximum_ball_amount_input, amount)
        self.step(f"Fill Maximum Ball Amount: {amount}")

    # ── Time-based rate ──────────────────────────────────────────────────────────

    def get_time_slot_label(self, index: int = 1) -> str:
        label = self.get_text(L.time_slot_label_by_index % index)
        self.step(f"Read Time Slot #{index} Label")
        return label

    def fill_time_slot_price(self, time: str,price: str):
        self.fill(L.time_slot_price_by_index % time, price)
        self.step(f"Fill Time Slot #{time} Price: {price}")

    def delete_time_slot(self, index: int = 1):
        self.click(L.time_slot_delete_btn_by_index % index)
        self.step(f"Delete Time Slot #{index}")

    def click_add_time_set(self):
        self.click(L.add_another_time_set_btn)
        self.step("Click Add Another Time Set")

    # ══════════════════════════════════════════════════════════════════════════
    # Advanced settings (driving range)
    # ══════════════════════════════════════════════════════════════════════════

    def toggle_advanced(self, row_title: str):
        """Generic advanced-settings toggle by its row title (e.g. 'Bay limit')."""
        self.click(L.toggle_by_row_title % row_title)
        self.step(f"Toggle Advanced Setting: {row_title}")

    def toggle_bay_limit(self):
        self.click(L.bay_limit_toggle)
        self.step("Toggle Bay Limit")

    def fill_bay_limit_value(self, value: str):
        self.fill(L.bay_limit_value_input, value)
        self.step(f"Fill Bay Limit Value: {value}")

    def toggle_earliest_booking_dr(self):
        self.click(L.earliest_booking_time_toggle)
        self.step("Toggle Earliest Booking Time")

    def fill_earliest_booking_days(self, days: str):
        self.fill(L.earliest_booking_days_input, days)
        self.step(f"Fill Earliest Booking Days: {days}")

    def select_earlist_booking_type(self, earliest_type: str):
        self.click(L.earliest_booking_unit_toggle)
        self.click(L.earliest_booking_select % earliest_type)
        self.step("Select Earliest Booking Unit")

    def toggle_bookings_limit(self):
        self.click(L.number_of_bookings_limit_toggle)
        self.step("Toggle Number of Bookings Limit")

    def fill_bookings_limit_value(self, value: str):
        self.fill(L.number_of_bookings_limit_input, value)
        self.step(f"Fill Bookings Limit Value: {value}")

    def toggle_agree_terms(self):
        self.click(L.agree_terms_checkbox_toggle)
        self.step("Toggle Agree Terms & Conditions")

    # ══════════════════════════════════════════════════════════════════════════
    # Driving range terms & conditions (Quill editor)
    # ══════════════════════════════════════════════════════════════════════════

    def fill_terms(self, text: str):
        self.click(L.terms_conditions_editor_content)
        self.fill(L.terms_conditions_editor_content, text)
        self.step("Fill Terms & Conditions")

    def terms_bold(self):
        self.click(L.terms_conditions_bold_btn); self.step("Terms - Bold")

    def terms_italic(self):
        self.click(L.terms_conditions_italic_btn); self.step("Terms - Italic")

    def terms_underline(self):
        self.click(L.terms_conditions_underline_btn); self.step("Terms - Underline")

    def terms_link(self):
        self.click(L.terms_conditions_link_btn); self.step("Terms - Link")

    def terms_ordered_list(self):
        self.click(L.terms_conditions_ordered_list_btn); self.step("Terms - Ordered List")

    def terms_bullet_list(self):
        self.click(L.terms_conditions_bullet_list_btn); self.step("Terms - Bullet List")

    def terms_clean_format(self):
        self.click(L.terms_conditions_clean_format_btn); self.step("Terms - Clean Format")

    # ── Post-payment disclaimer (driving range) ─────────────────────────────────

    def toggle_post_payment_disclaimer(self):
        self.click(L.post_payment_disclaimer_toggle)
        self.step("Toggle Post-Payment Disclaimer")

    def fill_disclaimer(self, text: str):
        self.fill(L.disclaimer_textarea, text)
        self.step("Fill Disclaimer Message")

    def select_minutes_before(self):
        self.click(L.minutes_before_option); self.step("Select 'minutes before'")

    def select_days_before(self):
        self.click(L.days_before_option); self.step("Select 'days before'")

    # ══════════════════════════════════════════════════════════════════════════
    # Cancellations & reschedules
    # ══════════════════════════════════════════════════════════════════════════

    def toggle_allow_cancellation(self):
        self.click(L.allow_cancellation_toggle)
        self.step("Toggle Allow Cancellation")

    def toggle_allow_reschedule(self):
        self.click(L.allow_reschedule_toggle)
        self.step("Toggle Allow Reschedule")

    def click_add_cancellation_condition(self):
        self.click(L.add_cancellation_condition_btn)
        self.step("Click Add Cancellation Condition")

    def click_add_reschedule_condition(self):
        self.click(L.add_reschedule_condition_btn)
        self.step("Click Add Reschedule Condition")

    def fill_default_cancellation_refund(self, refund: str):
        self.fill(L.cancellation_default_refund_input, refund)
        self.step(f"Fill Default Cancellation Refund: {refund}")

    def select_default_cancellation_promo_status(self, status: str):
        self.fill(L.cancellation_default_promo_status_search_input, status)
        self.press_enter(L.cancellation_default_promo_status_search_input)
        self.step(f"Select Default Cancellation Promo Status: {status}")

    def fill_cancellation_condition_duration(self, duration: str, index: int = 1):
        self.fill(L.cancellation_condition_duration_by_index % index, duration)
        self.step(f"Fill Cancellation Condition #{index} Duration: {duration}")

    def open_cancellation_duration_unit(self, index: int = 1):
        self.click(L.cancellation_condition_duration_unit_btn_by_index % index)
        self.step(f"Open Cancellation Condition #{index} Duration Unit")

    def fill_cancellation_condition_refund(self, refund: str, index: int = 2):
        self.fill(L.cancellation_condition_refund_by_index % index, refund)
        self.step(f"Fill Cancellation Condition Refund (#{index}): {refund}")

    def delete_cancellation_condition(self, index: int = 1):
        self.click(L.cancellation_condition_delete_icon_by_index % index)
        self.step(f"Delete Cancellation Condition #{index}")

    def select_default_reschedule_status(self, status: str):
        self.fill(L.reschedule_default_status_search_input, status)
        self.press_enter(L.reschedule_default_status_search_input)
        self.step(f"Select Default Reschedule Status: {status}")

    def fill_default_reschedule_charge(self, charge: str):
        self.fill(L.reschedule_default_charge_fee_input, charge)
        self.step(f"Fill Default Reschedule Charge: {charge}")

    def fill_reschedule_condition_duration(self, duration: str, index: int = 1):
        self.fill(L.reschedule_condition_duration_by_index % index, duration)
        self.step(f"Fill Reschedule Condition #{index} Duration: {duration}")

    def fill_reschedule_condition_charge(self, charge: str, index: int = 2):
        self.fill(L.reschedule_condition_charge_fee_by_index % index, charge)
        self.step(f"Fill Reschedule Condition Charge (#{index}): {charge}")

    def delete_reschedule_condition(self, index: int = 1):
        self.click(L.reschedule_condition_delete_icon_by_index % index)
        self.step(f"Delete Reschedule Condition #{index}")

    def open_duration_unit_trigger(self, index: int = 1):
        self.click(L.duration_unit_trigger_by_index % index)
        self.step(f"Open Duration Unit Trigger #{index}")

    def select_duration_unit(self, unit_text: str):
        self.click(L.duration_unit_option_by_text % unit_text)
        self.step(f"Select Duration Unit: {unit_text}")

    # ══════════════════════════════════════════════════════════════════════════
    # Rentals & add-ons
    # ══════════════════════════════════════════════════════════════════════════

    def fill_rental_name(self, name: str, index: int = 1):
        self.fill(L.rentals_addon_name_by_index % index, name)
        self.step(f"Fill Rental #{index} Name: {name}")

    def fill_rental_amount(self, amount: str, index: int = 1):
        self.fill(L.rentals_addon_amount_by_index % index, amount)
        self.step(f"Fill Rental #{index} Amount: {amount}")

    def delete_rental(self, index: int = 1):
        self.click(L.rentals_addon_delete_btn_by_index % index)
        self.step(f"Delete Rental #{index}")

    def click_add_rental(self):
        self.click(L.add_another_rentals_addon_btn)
        self.step("Click Add Another Rental & Add-on")

    # ══════════════════════════════════════════════════════════════════════════
    # Tee time profile
    # ══════════════════════════════════════════════════════════════════════════

    def fill_about_tee_time(self, text: str):
        self.click(L.tee_time_editor_content)
        self.fill(L.tee_time_editor_content, text)
        self.step("Fill About Tee Time")

    def upload_tt_cover_photo(self, file_path: str):
        self.upload_file(L.cover_photo_file_input, file_path)
        self.step("Upload Tee Time Cover Photo")

    def upload_tt_photo_slot(self, index: str, file_path: str):
        self.upload_file(L.tee_time_photo_slot_file_input_by_index % index, file_path)
        self.step(f"Upload Tee Time Photo Slot: {index}")

    # ── Amenities ────────────────────────────────────────────────────────────────

    def toggle_amenity(self, amenity_name: str):
        """amenity_name = 'Night golf', 'Pro shop', 'Caddy & golf carts', …"""
        self.click(L.amenity_checkbox_by_text % amenity_name)
        self.step(f"Toggle Amenity: {amenity_name}")

    # ── More information ─────────────────────────────────────────────────────────

    def fill_number_of_holes(self, value: str):
        self.fill(L.number_of_holes_input, value)
        self.step(f"Fill Number of Holes: {value}")

    def fill_par(self, value: str):
        self.fill(L.par_input, value)
        self.step(f"Fill Par: {value}")

    def fill_length(self, value: str):
        self.fill(L.length_in_meter_input, value)
        self.step(f"Fill Length (metres): {value}")

    def fill_established_year(self, year: str):
        self.fill(L.established_year_input, year)
        self.step(f"Fill Established Year: {year}")

    def fill_course_type(self, course_type: str):
        self.fill(L.course_type_input, course_type)
        self.step(f"Fill Course Type: {course_type}")

    def fill_grass_type(self, grass_type: str):
        self.fill(L.grass_type_input, grass_type)
        self.step(f"Fill Grass Type: {grass_type}")

    def fill_designer(self, designer: str):
        self.fill(L.designer_input, designer)
        self.step(f"Fill Designer: {designer}")

    def fill_gc_terms(self, text: str):
        self.click(L.golf_course_terms_editor_content)
        self.fill(L.golf_course_terms_editor_content, text)
        self.step("Fill Golf Course Terms & Conditions")

    def add_gc_keyword(self, keyword: str):
        self.fill(L.golf_course_keywords_input, keyword)
        self.press_enter(L.golf_course_keywords_input)
        self.step(f"Add Golf Course Keyword: {keyword}")

    # ══════════════════════════════════════════════════════════════════════════
    # Tee time settings — operational time
    # ══════════════════════════════════════════════════════════════════════════

    def set_daytime_start(self, hour: str, minute: str):
        self.fill(L.daytime_start_hour_input, hour)
        self.fill(L.daytime_start_minute_input, minute)
        self.step(f"Set Daytime Start: {hour}:{minute}")

    def set_daytime_end(self, hour: str, minute: str):
        self.fill(L.daytime_end_hour_input, hour)
        self.fill(L.daytime_end_minute_input, minute)
        self.step(f"Set Daytime End: {hour}:{minute}")

    def fill_daytime_interval(self, interval: str):
        self.fill(L.daytime_time_interval_input, interval)
        self.step(f"Fill Daytime Interval: {interval}")

    def toggle_night_golf(self):
        self.click(L.enable_night_golf_toggle)
        self.step("Toggle Enable Night Golf Session")

    def set_nighttime_start(self, hour: str, minute: str):
        self.fill(L.nighttime_start_hour_input, hour)
        self.fill(L.nighttime_start_minute_input, minute)
        self.step(f"Set Nighttime Start: {hour}:{minute}")

    def set_nighttime_end(self, hour: str, minute: str):
        self.fill(L.nighttime_end_hour_input, hour)
        self.fill(L.nighttime_end_minute_input, minute)
        self.step(f"Set Nighttime End: {hour}:{minute}")

    def fill_nighttime_interval(self, interval: str):
        self.fill(L.nighttime_time_interval_input, interval)
        self.step(f"Fill Nighttime Interval: {interval}")

    # ── Advanced settings (tee time) ─────────────────────────────────────────────

    def toggle_tt_earliest_booking(self):
        self.click(L.earliest_booking_time_toggle)
        self.step("Toggle Tee Time Earliest Booking")

    def fill_book_latest_number(self, value: str):
        self.fill(L.book_latest_number_input, value)
        self.step(f"Fill Players Must Book Latest: {value}")

    def select_book_latest_unit(self, value: str):
        self.page.locator(L.book_latest_unit_select).first.select_option(value=value)
        self.step(f"Select Book Latest Unit: {value}")

    def toggle_minimum_players(self):
        self.click(L.minimum_players_toggle)
        self.step("Toggle Minimum Players for Booking")

    def click_add_minimum_players_condition(self):
        self.click(L.add_minimum_players_condition_btn)
        self.step("Click Add Minimum Players Condition")

    def toggle_tt_post_payment_disclaimer(self):
        self.click(L.post_payment_disclaimer_toggle_tee_time)
        self.step("Toggle Tee Time Post-Payment Disclaimer")

    def fill_tt_disclaimer(self, text: str):
        self.fill(L.disclaimer_textarea, text)
        self.step("Fill Tee Time Disclaimer")

    # ══════════════════════════════════════════════════════════════════════════
    # Add minimum players condition modal
    # ══════════════════════════════════════════════════════════════════════════

    def verify_min_players_modal(self, timeout: int = 10_000):
        self.wait_visible(L.add_min_players_modal_title, timeout)
        self.step("Verify Add Minimum Players Modal Opened")

    def close_min_players_modal(self):
        self.click(L.add_min_players_modal_close_btn)
        self.step("Close Add Minimum Players Modal")

    def select_minimum_player(self, value: str):
        self.page.locator(L.minimum_player_select).first.select_option(value=value)
        self.step(f"Select Minimum Player: {value}")

    def set_condition_time_range(self, start_hh: str, start_mm: str, end_hh: str, end_mm: str):
        self.fill(L.time_range_start_hour_input, start_hh)
        self.fill(L.time_range_start_minute_input, start_mm)
        self.fill(L.time_range_end_hour_input, end_hh)
        self.fill(L.time_range_end_minute_input, end_mm)
        self.step(f"Set Time Range Condition: {start_hh}:{start_mm}-{end_hh}:{end_mm}")

    def toggle_day_condition(self, day_name: str):
        """day_name = 'Monday' … 'Sunday' or 'Public Holiday'."""
        self.click(L.day_condition_checkbox_by_text % day_name)
        self.step(f"Toggle Day Condition: {day_name}")

    def click_min_players_cancel(self):
        self.click(L.add_min_players_cancel_btn)
        self.step("Click Cancel (Minimum Players)")

    def click_save_min_players_condition(self):
        self.click(L.save_min_players_condition_btn)
        self.step("Click Save Minimum Players Condition")

    # ══════════════════════════════════════════════════════════════════════════
    # Tee time add-ons
    # ══════════════════════════════════════════════════════════════════════════

    def fill_tt_addon_name(self, name: str, index: int = 1):
        self.fill(L.tee_time_addon_name_by_index % index, name)
        self.step(f"Fill Tee Time Add-on #{index} Name: {name}")

    def fill_tt_addon_amount(self, amount: str, index: int = 1):
        self.fill(L.tee_time_addon_amount_by_index % index, amount)
        self.step(f"Fill Tee Time Add-on #{index} Amount: {amount}")

    def click_add_tt_addon(self):
        self.click(L.add_another_addon_btn)
        self.step("Click Add Another Tee Time Add-on")

    def toggle_included_in_price(self, item: str):
        """item = 'Green fee', 'Cart', 'Caddy', 'Insurance'."""
        self.click(L.included_in_price_checkbox_by_text % item)
        self.step(f"Toggle Included in Price: {item}")

    def verify_included_in_price_error(self):
        self.expect_visible(L.select_at_least_one_error)
        self.step("Verify 'Select at least one item' Error")
    
    def click_save_golf_course(self):
        self.click(L.finish_and_save_location_btn)
        self.step("Click Save Golf Course")

    # ══════════════════════════════════════════════════════════════════════════
    # Section verifications (heading is visible)
    # ══════════════════════════════════════════════════════════════════════════

    # def _verify_heading(self, locator: str, name: str):
    #     self.expect_visible(locator)
    #     self.step(f"Verify Section: {name}")

    # def verify_online_status_section(self):
    #     self._verify_heading(L.online_status_heading, "Online status")

    # def verify_root_accounts_section(self):
    #     self._verify_heading(L.root_accounts_heading, "Root accounts")

    # def verify_driving_range_photos_section(self):
    #     self._verify_heading(L.driving_range_photos_heading, "Driving range photos")

    # def verify_all_photos_section(self):
    #     self._verify_heading(L.all_photos_heading, "All photos")

    # def verify_driving_range_keywords_section(self):
    #     self._verify_heading(L.driving_range_keywords_heading, "Driving range keywords")

    # def verify_bay_settings_section(self):
    #     self._verify_heading(L.bay_settings_heading, "Bay settings")

    # def verify_bay_profile_section(self):
    #     self._verify_heading(L.bay_profile_heading, "Bay profile")

    # def verify_bay_photos_section(self):
    #     self._verify_heading(L.bay_photos_heading, "Bay photos")

    # def verify_driving_range_time_slots_section(self):
    #     self._verify_heading(L.driving_range_time_slots_heading, "Driving range time & slots")

    # def verify_driving_range_published_rate_section(self):
    #     self._verify_heading(L.driving_range_published_rate_heading, "Driving range published rate")

    # def verify_advanced_settings_section(self):
    #     self._verify_heading(L.advanced_settings_heading, "Advanced settings")

    # def verify_terms_conditions_section(self):
    #     self._verify_heading(L.terms_conditions_heading, "Driving range terms & conditions")

    # def verify_post_payment_disclaimer_section(self):
    #     self._verify_heading(L.post_payment_disclaimer_heading, "Post-payment disclaimer")

    # def verify_cancellations_reschedules_section(self):
    #     self._verify_heading(L.cancellations_reschedules_heading, "Cancellations & reschedules")

    # def verify_rentals_addons_section(self):
    #     self._verify_heading(L.rentals_addons_heading, "Rentals & add-ons")

    # def verify_about_tee_time_section(self):
    #     self._verify_heading(L.about_tee_time_heading, "About tee time")

    # def verify_tee_time_photos_section(self):
    #     self._verify_heading(L.tee_time_photos_heading, "Tee time photos")

    # def verify_amenities_section(self):
    #     self._verify_heading(L.amenities_heading, "Amenities")

    # def verify_more_information_section(self):
    #     self._verify_heading(L.more_information_heading, "More information")

    # def verify_golf_course_terms_section(self):
    #     self._verify_heading(L.golf_course_terms_conditions_heading, "Golf course terms & conditions")

    # def verify_golf_course_keywords_section(self):
    #     self._verify_heading(L.golf_course_keywords_heading, "Golf course keywords")

    # def verify_tee_time_operational_time_section(self):
    #     self._verify_heading(L.tee_time_operational_time_heading, "Tee time operational time")

    # def verify_tee_time_addons_section(self):
    #     self._verify_heading(L.tee_time_addons_heading, "Tee time add-ons")
