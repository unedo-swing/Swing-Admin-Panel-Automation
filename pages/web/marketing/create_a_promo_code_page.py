from pages.web.base_page import BasePage
from locators.web.marketing.create_a_promo_code_locators import CreateAPromoCodeLocators
import time


class CreateAPromoCodePage(BasePage):

    # ── Header ─────────────────────────────────────────────────────────────────

    def verify_header_title(self):
        self.expect_visible(CreateAPromoCodeLocators.create_promo_header_title)
        self.step("Verify Create New Promo Code Header Title")

    def click_close(self):
        self.click(CreateAPromoCodeLocators.create_promo_header_close_btn)
        self.step("Click Close Button")

    def click_save(self):
        self.click(CreateAPromoCodeLocators.create_promo_header_save_btn)
        self.step("Click Save Promo Code")

    # ── Promo code information section ─────────────────────────────────────────

    def verify_info_section_title(self):
        self.expect_visible(CreateAPromoCodeLocators.create_promo_info_title)
        self.step("Verify Promo Code Information Section Title")

    def select_promo_type(self, promo_type: str):
        self.click(CreateAPromoCodeLocators.create_promo_type_select)
        self.fill(CreateAPromoCodeLocators.create_promo_type_select, promo_type)
        self.press_enter()
        self.step(f"Select Promo Code Type: {promo_type}")

    def fill_title(self, title: str):
        self.fill(CreateAPromoCodeLocators.create_promo_title_input, title)
        self.step(f"Fill Promo Code Title: {title}")

    def fill_code(self, code: str):
        self.fill(CreateAPromoCodeLocators.create_promo_code_input, code)
        self.step(f"Fill Promo Code: {code}")

    def fill_quantity(self, quantity: str):
        self.fill(CreateAPromoCodeLocators.create_promo_quantity_input, quantity)
        self.step(f"Fill Quantity: {quantity}")

    def click_category_select(self):
        self.click(CreateAPromoCodeLocators.create_promo_category_select)
        self.step("Click Promo Code Category Select")

    def select_category_option(self, category: str):
        self.fill(CreateAPromoCodeLocators.create_promo_category_select, category)
        time.sleep(2)
        self.press_enter()
        self.step(f"Select Category: {category}")

    def fill_description(self, description: str):
        self.fill(CreateAPromoCodeLocators.create_promo_description_textarea, description)
        self.step(f"Fill Description: {description}")

    # ── Amount & Limits section ────────────────────────────────────────────────

    def verify_amount_limits_section_title(self):
        self.expect_visible(CreateAPromoCodeLocators.create_promo_amount_limits_title)
        self.step("Verify Amount & Limits Section Title")

    def select_amount_type(self, amount_type: str):
        self.click(CreateAPromoCodeLocators.create_promo_amount_type_select)
        self.fill(CreateAPromoCodeLocators.create_promo_amount_type_select, amount_type)
        self.press_enter()
        # self.click(CreateAPromoCodeLocators.create_promo_amount_type_option % amount_type)
        self.step(f"Select Amount Type: {amount_type}")

    def select_amount_type_percentage(self):
        self.click(CreateAPromoCodeLocators.create_promo_amount_type_select)
        self.click(CreateAPromoCodeLocators.create_promo_amount_type_percentage)
        self.step("Select Amount Type: Percentage (%)")

    def select_amount_type_fix_value(self):
        self.click(CreateAPromoCodeLocators.create_promo_amount_type_select)
        self.click(CreateAPromoCodeLocators.create_promo_amount_type_fix_value)
        self.step("Select Amount Type: Fix Value (Rp)")

    def fill_percentage_amount(self, percentage: str):
        self.fill(CreateAPromoCodeLocators.create_promo_percentage_input, percentage)
        self.step(f"Fill Percentage Amount: {percentage}")

    def fill_fix_value_amount(self, amount: str):
        self.fill(CreateAPromoCodeLocators.create_promo_fix_value_input, amount)
        self.step(f"Fill Fix Value Amount: {amount}")

    def verify_fix_value_error(self):
        self.expect_visible(CreateAPromoCodeLocators.create_promo_fix_value_error)
        self.step("Verify Fix Value Error: Amount value must be at least 1")

    # ── Minimum purchase toggle ────────────────────────────────────────────────

    def toggle_min_purchase(self):
        self.click(CreateAPromoCodeLocators.create_promo_min_purchase_toggle)
        self.step("Toggle Minimum Purchase")

    def fill_min_purchase_amount(self, amount: str):
        self.fill(CreateAPromoCodeLocators.create_promo_min_purchase_amount_input, amount)
        self.step(f"Fill Minimum Purchase Amount: {amount}")

    # ── Maximum amount cap toggle ──────────────────────────────────────────────

    def toggle_max_cap(self):
        self.click(CreateAPromoCodeLocators.create_promo_max_cap_toggle)
        self.step("Toggle Maximum Amount Cap")

    def fill_max_cap_amount(self, amount: str):
        self.fill(CreateAPromoCodeLocators.create_promo_max_cap_amount_input, amount)
        self.step(f"Fill Maximum Cap Amount: {amount}")

    # ── Maximum usage toggle ───────────────────────────────────────────────────

    def toggle_max_usage(self):
        self.click(CreateAPromoCodeLocators.create_promo_max_usage_toggle)
        self.step("Toggle Maximum Usage")

    def fill_max_usage_count(self, count: str):
        self.fill(CreateAPromoCodeLocators.create_promo_max_usage_count_input, count)
        self.step(f"Fill Maximum Usage Count: {count}")

    # ── Quota limit toggle ─────────────────────────────────────────────────────

    def toggle_quota_limit(self):
        self.click(CreateAPromoCodeLocators.create_promo_quota_limit_toggle)
        self.step("Toggle Quota Limit")

    def fill_quota_limit(self, quota: str):
        self.fill(CreateAPromoCodeLocators.create_promo_quota_limit_input, quota)
        self.step(f"Fill Quota Limit: {quota}")

    # ── Eligibility section ────────────────────────────────────────────────────

    def verify_eligibility_section_title(self):
        self.expect_visible(CreateAPromoCodeLocators.create_promo_eligibility_title)
        self.step("Verify Eligibility Section Title")

    # ── Specific golf course toggle ────────────────────────────────────────────

    def toggle_specific_golf_course(self):
        self.click(CreateAPromoCodeLocators.create_promo_specific_gc_toggle)
        self.step("Toggle Eligible on Specific Golf Course")

    def click_select_all_courses(self):
        self.click(CreateAPromoCodeLocators.create_promo_select_all_courses)
        self.step("Click Select All Courses")

    def select_course_by_name(self, course_name: str):
        self.click(CreateAPromoCodeLocators.create_promo_course_checkbox % course_name)
        self.step(f"Select Golf Course: {course_name}")

    def select_bay_by_name(self, course_name: str, bay_name: str):
        self.click(CreateAPromoCodeLocators.create_promo_bay_checkbox % (course_name, bay_name))
        self.step(f"Select Bay: {bay_name} under {course_name}")

    # ── Schedule validity ──────────────────────────────────────────────────────

    def select_schedule_type(self, schedule_type: str):
        self.click(CreateAPromoCodeLocators.create_promo_schedule_type_select)
        self.fill(CreateAPromoCodeLocators.create_promo_schedule_type_select)
        self.press_enter()
        # self.click(CreateAPromoCodeLocators.create_promo_schedule_type_option % schedule_type)
        self.step(f"Select Schedule Type: {schedule_type}")

    def select_schedule_date_range(self):
        self.click(CreateAPromoCodeLocators.create_promo_schedule_type_select)
        self.fill(CreateAPromoCodeLocators.create_promo_schedule_type_select, "Date")
        self.press_enter()
        self.step("Select Schedule Type: Date Range")

    def select_schedule_duration(self):
        self.click(CreateAPromoCodeLocators.create_promo_schedule_type_select)
        self.fill(CreateAPromoCodeLocators.create_promo_schedule_type_select, "Duration")
        self.press_enter()
        self.step("Select Schedule Type: Duration after redeemed")

    def fill_start_date(self, date: str):
        self._fill_datepicker(CreateAPromoCodeLocators.create_promo_start_date_input, date)
        self.step(f"Fill Start Date: {date}")

    def fill_end_date(self, date: str):
        self._fill_datepicker(CreateAPromoCodeLocators.create_promo_end_date_input, date)
        self.step(f"Fill End Date: {date}")

    def _fill_datepicker(self, selector: str, date: str):
        el = self.page.locator(selector).first
        el.wait_for(state="visible")
        el.scroll_into_view_if_needed()
        el.click()
        el.press("Meta+a")
        # el.press("Backspace")
        el.fill(date)

    def fill_duration_value(self, value: str):
        self.fill(CreateAPromoCodeLocators.create_promo_duration_val_input, value)
        self.step(f"Fill Duration Value: {value}")

    def select_duration_unit(self, unit: str):
        self.click(CreateAPromoCodeLocators.create_promo_duration_unit_select)
        self.fill(CreateAPromoCodeLocators.create_promo_duration_unit_select,  unit)
        self.press_enter()
        self.step(f"Select Duration Unit: {unit}")

    # ── Time validity toggle ───────────────────────────────────────────────────

    def toggle_time_validity(self):
        self.click(CreateAPromoCodeLocators.create_promo_time_validity_toggle)
        self.step("Toggle Time Validity")

    def fill_start_time(self, hh: str, mm: str):
        self.fill(CreateAPromoCodeLocators.create_promo_start_time_hh, hh)
        self.fill(CreateAPromoCodeLocators.create_promo_start_time_mm, mm)
        self.step(f"Fill Start Time: {hh}:{mm}")

    def fill_end_time(self, hh: str, mm: str):
        self.fill(CreateAPromoCodeLocators.create_promo_end_time_hh, hh)
        self.fill(CreateAPromoCodeLocators.create_promo_end_time_mm, mm)
        self.step(f"Fill End Time: {hh}:{mm}")

    # ── Day validity toggle ────────────────────────────────────────────────────

    def toggle_day_validity(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_validity_toggle)
        self.step("Toggle Day Validity")

    def select_day_sunday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_sunday)
        self.step("Select Day: Sunday")

    def select_day_monday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_monday)
        self.step("Select Day: Monday")

    def select_day_tuesday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_tuesday)
        self.step("Select Day: Tuesday")

    def select_day_wednesday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_wednesday)
        self.step("Select Day: Wednesday")

    def select_day_thursday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_thursday)
        self.step("Select Day: Thursday")

    def select_day_friday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_friday)
        self.step("Select Day: Friday")

    def select_day_saturday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_saturday)
        self.step("Select Day: Saturday")

    def select_day_public_holiday(self):
        self.click(CreateAPromoCodeLocators.create_promo_day_public_holiday)
        self.step("Select Day: Public Holiday")

    def select_day_by_value(self, day_value: str):
        day_list = day_value.split(",")
        for day in day_list:
            self.click(CreateAPromoCodeLocators.create_promo_day_label % day)
        
        self.step(f"Select Day Validity")
    

    # ── Latest time from booking validity toggle ───────────────────────────────

    def toggle_booking_validity(self):
        self.click(CreateAPromoCodeLocators.create_promo_booking_validity_toggle)
        self.step("Toggle Latest Time from Booking Validity")

    def fill_booking_validity_days(self, days: str):
        self.fill(CreateAPromoCodeLocators.create_promo_booking_validity_days_input, days)
        self.step(f"Fill Booking Validity Days: {days}")

    # ── Tournament eligibility toggle ──────────────────────────────────────────

    def toggle_specific_tournament(self):
        self.click(CreateAPromoCodeLocators.create_promo_specific_tournament_toggle)
        self.step("Toggle Apply on Specific Tournaments")

    def click_select_all_tournaments(self):
        self.click(CreateAPromoCodeLocators.create_promo_select_all_tournaments_checkbox)
        self.step("Click Select All Tournaments")

    def select_tournament_by_name(self, name: str):
        self.click(CreateAPromoCodeLocators.create_promo_tournament_checkbox_by_name % name)
        self.step(f"Select Tournament: {name}")

    def select_tournament_by_id(self, tournament_id: str):
        self.click(CreateAPromoCodeLocators.create_promo_tournament_checkbox_by_id % tournament_id)
        self.step(f"Select Tournament ID: {tournament_id}")

    # ── Specific player toggle ─────────────────────────────────────────────────

    def toggle_specific_player(self):
        self.click(CreateAPromoCodeLocators.create_promo_specific_player_toggle)
        self.step("Toggle Apply on Specific Player")

    def click_player_select(self):
        self.click(CreateAPromoCodeLocators.create_promo_player_select)
        self.step("Click Specific Player Select")

    def search_and_select_player(self, player_name: str):
        self.fill(CreateAPromoCodeLocators.create_promo_player_select, player_name)
        self.click(CreateAPromoCodeLocators.create_promo_player_option % player_name)
        self.step(f"Select Specific Player: {player_name}")

    # ── Campaign association section ───────────────────────────────────────────

    def verify_campaign_section_title(self):
        self.expect_visible(CreateAPromoCodeLocators.create_promo_campaign_title)
        self.step("Verify Campaign Association Section Title")

    def click_campaign_select(self):
        self.click(CreateAPromoCodeLocators.create_promo_campaign_select)
        self.step("Click Campaign Select")

    # ── Cofunding toggle ───────────────────────────────────────────────────────

    def toggle_cofunding(self):
        self.click(CreateAPromoCodeLocators.create_promo_cofunding_toggle)
        self.step("Toggle Cofunding")

    def fill_swing_percentage(self, percentage: str):
        self.fill(CreateAPromoCodeLocators.create_promo_swing_percentage_input, percentage)
        self.step(f"Fill Percentage Covered by Swing: {percentage}")

    def fill_partner_percentage(self, percentage: str):
        self.fill(CreateAPromoCodeLocators.create_promo_partner_percentage_input, percentage)
        self.step(f"Fill Percentage Covered by Partners: {percentage}")

    # ── Buy X Get Y (BXGY) ─────────────────────────────────────────────────────

    def select_bxgy_type(self, bxgy_type: str):
        self.click(CreateAPromoCodeLocators.create_promo_amount_buy_x_get_y_input)
        self.fill(CreateAPromoCodeLocators.create_promo_amount_buy_x_get_y_input, bxgy_type)
        self.press_enter()
        self.step(f"Select BXGY Type: {bxgy_type}")

    def fill_bxgy_tag(self, tag: str):
        self.fill(CreateAPromoCodeLocators.create_promo_bxgy_tag_input, tag)
        self.step(f"Fill BXGY Tag: {tag}")

    def verify_bxgy_conditions_title(self):
        self.expect_visible(CreateAPromoCodeLocators.create_promo_bxgy_conditions_title)
        self.step("Verify BXGY Conditions Section Title")

    def click_add_another_bxgy_condition(self):
        self.click(CreateAPromoCodeLocators.create_promo_add_another_bxgy_condition_button)
        self.step("Click Add Another BXGY Condition")

    def fill_bxgy_if_buy(self, index: int, value: str):
        self.fill(CreateAPromoCodeLocators.create_promo_bxgy_if_buy_input_index % index, value)
        self.step(f"Fill BXGY Condition {index} — If Buy: {value}")

    def fill_bxgy_then_get(self, index: int, value: str):
        self.fill(CreateAPromoCodeLocators.create_promo_bxgy_then_get_input_index % index, value)
        self.step(f"Fill BXGY Condition {index} — Then Get: {value}")

    def fill_bxgy_limit_at(self, index: int, value: str):
        self.fill(CreateAPromoCodeLocators.create_promo_bxgy_limit_at_input_index % index, value)
        self.step(f"Fill BXGY Condition {index} — Limit At: {value}")

    def delete_bxgy_condition(self, index: int):
        self.click(CreateAPromoCodeLocators.create_promo_bxgy_delete_button % index)
        self.step(f"Delete BXGY Condition {index}")
