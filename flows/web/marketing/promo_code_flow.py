from pages.web.dashboard.dashboard_page import DashboardPage
from pages.web.dashboard.sidemenu_page import SidemenuPage
from pages.web.marketing.side_menu_marketing_page import SideMenuMarketingPage
from pages.web.marketing.promo_code_list_page import PromoCodeListPage
from pages.web.marketing.create_a_promo_code_page import CreateAPromoCodePage
from flows.web.base_flow import BaseFlow


class PromoCodeFlow(BaseFlow):
    def __init__(
        self,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        side_menu: SideMenuMarketingPage,
        promo_code_list: PromoCodeListPage,
        create_a_promo_code: CreateAPromoCodePage,
    ):
        self.dashboard = dashboard
        self.sidemenu = sidemenu
        self.side_menu = side_menu
        self.promo_code_list = promo_code_list
        self.create_a_promo_code = create_a_promo_code

    # ── Navigation ─────────────────────────────────────────────────────────────
        

    def open_create_promo_code_page(self):
        self.dashboard.click_hamburger_menu()
        self.sidemenu.click_marketing()
        self.side_menu.click_promo_code_list()
        self.promo_code_list.wait_until_loaded()
        self.promo_code_list.verify_page_title()
        self.promo_code_list.click_create_new_promo_code()
        self.create_a_promo_code.verify_header_title()
    
    def open_promo_code_list_page(self):
        self.dashboard.click_hamburger_menu()
        self.sidemenu.click_marketing()
        self.side_menu.click_promo_code_list()
        self.promo_code_list.wait_until_loaded()
        self.promo_code_list.verify_page_title()

    # ── Form fillers ───────────────────────────────────────────────────────────

    def fill_promo_information(self, data):
        self.create_a_promo_code.select_promo_type(data["PROMO_TYPE"])
        self.create_a_promo_code.fill_title(data["PROMO_TITLE"])
        self.create_a_promo_code.fill_code(data["PROMO_CODE"])
        self.create_a_promo_code.fill_quantity(data["PROMO_QUANTITY"])
        self.create_a_promo_code.click_category_select()
        self.create_a_promo_code.select_category_option(data["PROMO_CATEGORY"])
        self.create_a_promo_code.fill_description(data["PROMO_DESCRIPTION"])

    def fill_amount(self, data, conditions = None):
        amount_type = data["AMOUNT_TYPE"]
        self.create_a_promo_code.select_amount_type(amount_type)
        if "Percentage" in amount_type:
            self.create_a_promo_code.fill_percentage_amount(data["AMOUNT_VALUE"])
        elif "Fix" in amount_type:
            self.create_a_promo_code.fill_fix_value_amount(data["AMOUNT_VALUE"])
        elif "Buy x" in amount_type:
            self.create_a_promo_code.select_bxgy_type(data["BXGY_TYPE"])
            self.create_a_promo_code.fill_bxgy_tag(data["BXGY_TAG"])
            self.fill_bxgy_condition(conditions)
        else:
            print(f"Amount type not handled: {amount_type}")
    
    def fill_bxgy_condition(self, conditions):
        total_row = len(conditions)
        counter = 0
        for condition in conditions :
            self.create_a_promo_code.fill_bxgy_if_buy(counter + 1, condition["IF_BUY"])
            self.create_a_promo_code.fill_bxgy_then_get(counter + 1, condition["THEN_GET"])
            if condition.get("LIMIT_AT"):
                self.create_a_promo_code.fill_bxgy_limit_at(counter + 1, condition["LIMIT_AT"])
            if counter >= total_row - 1:   # sudah di condition terakhir
                break
            self.create_a_promo_code.click_add_another_bxgy_condition()
            counter += 1

    def fill_limit(self, data):
        if data.get("MIN_PURCHASE"):
            self.create_a_promo_code.toggle_min_purchase()
            self.create_a_promo_code.fill_min_purchase_amount(data["MIN_PURCHASE"])

        if data.get("MAX_USAGE"):
            self.create_a_promo_code.toggle_max_usage()
            self.create_a_promo_code.fill_max_usage_count(data["MAX_USAGE"])

        if data.get("QUOTA_LIMIT"):
            self.create_a_promo_code.toggle_quota_limit()
            self.create_a_promo_code.fill_quota_limit(data["QUOTA_LIMIT"])

        if data.get("MAXIMUM_AMOUNT_CAP"):
            self.create_a_promo_code.toggle_max_cap()
            self.create_a_promo_code.fill_max_cap_amount(data["MAXIMUM_AMOUNT_CAP"])

    def fill_eligibility_specific_course(self, data, i):
        if data.get("GOLF_COURSE"):
            if i == 0:
                self.create_a_promo_code.toggle_specific_golf_course()
            if data["GOLF_COURSE"].strip().lower() == "all":
                self.create_a_promo_code.click_select_all_courses()
            elif data.get("BAY_TYPE"):
                if data["BAY_TYPE"].strip().lower() == "all":
                    self.create_a_promo_code.select_course_by_name(data["GOLF_COURSE"])
                else:
                    for bay_type in data["BAY_TYPE"].split(","):
                        self.create_a_promo_code.select_bay_by_name(
                            data["GOLF_COURSE"], bay_type.strip()
                        )
            else:
                self.create_a_promo_code.select_course_by_name(data["GOLF_COURSE"])

        if data.get("TOURNAMENT_NAME"):
            if i == 0:
                self.create_a_promo_code.toggle_specific_tournament()
            if data["TOURNAMENT_NAME"].strip().lower() == "all":
                self.create_a_promo_code.click_select_all_tournaments()
            else:
                self.create_a_promo_code.select_tournament_by_name(data["TOURNAMENT_NAME"])
            if data.get("PLAYER_NAME"):
                self.create_a_promo_code.toggle_specific_player()
                self.create_a_promo_code.search_and_select_player(data["PLAYER_NAME"])

    
    def fill_eligibilty_schedule(self, data):
        schedule = data["SCHEDULE_TYPE"]
        if "Date" in schedule:
            self.create_a_promo_code.select_schedule_date_range()
            self.create_a_promo_code.fill_start_date(data["START_DATE"])
            self.create_a_promo_code.fill_end_date(data["END_DATE"])
        else:
            self.create_a_promo_code.select_schedule_duration()
            self.create_a_promo_code.fill_duration_value(data["DURATION_VAL"])
            self.create_a_promo_code.select_duration_unit(data["DURATION_UNIT"])

        if data.get("START_TIME") and data.get("END_TIME"):
            self.create_a_promo_code.toggle_time_validity()
            hh_s, mm_s = str(data["START_TIME"]).split(":")
            hh_e, mm_e = str(data["END_TIME"]).split(":")
            self.create_a_promo_code.fill_start_time(hh_s, mm_s)
            self.create_a_promo_code.fill_end_time(hh_e, mm_e)

        if data.get("DAY_VALIDITY"):
            self.create_a_promo_code.toggle_day_validity()
            self.create_a_promo_code.select_day_by_value(data["DAY_VALIDITY"])

        if data.get("BOOKING_MIN_DAYS"):
            self.create_a_promo_code.toggle_booking_validity()
            self.create_a_promo_code.fill_booking_validity_days(data["BOOKING_MIN_DAYS"])
        
    def duplicate_promo_code_by_row(self, data):
        self.promo_code_list.search_promo_code(data["BULK_PROMO_CODE"])
        self.promo_code_list.verify_row_by_code(data["BULK_PROMO_CODE"])
        self.promo_code_list.click_action_dropdown_code(data["BULK_PROMO_CODE"])
        self.promo_code_list.click_action_duplicate_code(data["BULK_PROMO_CODE"])
    
    def fill_bulk_promo_code_by_row(self, data):
        self.promo_code_list.fill_bulk_notes(data["BULK_PROMO_NOTES"])
        self.promo_code_list.fill_bulk_starting_number(data["BULK_PROMO_STARTING_NUMBER"])
        self.promo_code_list.fill_bulk_ending_number(data["BULK_PROMO_ENDING_NUMBER"])
        if data["BULK_PROMO_SUFIX_OPTION"] == "Random":
            self.promo_code_list.select_suffix_random()
            self.promo_code_list.fill_suffix_length(data["BULK_PROMO_SUFIX_LENGTH"])
        elif data["BULK_PROMO_SUFIX_OPTION"] == "Predetermined":
            self.promo_code_list.select_suffix_predetermined()
            self.promo_code_list.fill_suffix(data["BULK_PROMO_SUFIX"])
        if data["BULK_KEEP_ORIGINAL_PROMO"] == "0":
            self.promo_code_list.toggle_keep_original()
            
    def duplicate_promo_by_action(self):
        self.promo_code_list.click_more_actions()
        self.promo_code_list.click_bulk_create()

    def fill_bulk_promo_code_by_action(self, data):
        self.promo_code_list.search_original_promo(data["BULK_PROMO_CODE"])
        self.promo_code_list.fill_bulk_notes(data["BULK_PROMO_NOTES"])
        self.promo_code_list.fill_bulk_starting_number(data["BULK_PROMO_STARTING_NUMBER"])
        self.promo_code_list.fill_bulk_ending_number(data["BULK_PROMO_ENDING_NUMBER"])
        if data["BULK_PROMO_SUFIX_OPTION"] == "Random":
            self.promo_code_list.select_suffix_random()
            self.promo_code_list.fill_suffix_length(data["BULK_PROMO_SUFIX_LENGTH"])
        elif data["BULK_PROMO_SUFIX_OPTION"] == "Predetermined":
            self.promo_code_list.select_suffix_predetermined()
            self.promo_code_list.fill_suffix(data["BULK_PROMO_SUFIX"])
        if data["BULK_KEEP_ORIGINAL_PROMO"] == "0":
            self.promo_code_list.toggle_keep_original()
    
    def duplicate_promo(self, data):
        self.promo_code_list.click_bulk_confirm_duplicate()
        self.promo_code_list.close_bulk_history_modal()
        self.promo_code_list.search_promo_code(data["BULK_PROMO_NAME"])
        self.promo_code_list.verify_after_duplicate_promo(data["BULK_KEEP_ORIGINAL_PROMO"], data["BULK_PROMO_ENDING_NUMBER"] )
    
    
            
            
        
        
        

    # ── Actions ────────────────────────────────────────────────────────────────

    def close_page_create_promo(self):
        self.create_a_promo_code.click_close()
        self.promo_code_list.wait_until_loaded()

    def save_promo_code(self, data):
        self.create_a_promo_code.click_save()
        self.promo_code_list.wait_until_loaded()
        self.promo_code_list.search_promo_code(data["PROMO_CODE"])
        self.promo_code_list.verify_row_by_code(data["PROMO_CODE"])

    def delete_promo_code_by_code(self, data):
        self.promo_code_list.search_promo_code(data["PROMO_CODE"])
        self.promo_code_list.verify_row_by_code(data["PROMO_CODE"])
        self.promo_code_list.click_action_dropdown_code(data["PROMO_CODE"])
        self.promo_code_list.click_action_delete_code(data["PROMO_CODE"])
        self.promo_code_list.verify_delete_modal()
        self.promo_code_list.confirm_delete_promo()
        self.promo_code_list.search_promo_code(data["PROMO_CODE"])
        self.promo_code_list.verify_no_promo_codes_found()
    
    
    def delete_promo_code_by_name(self, data):
        self.promo_code_list.search_promo_code(data["PROMO_NAME"])
        self.promo_code_list.verify_row_by_code(data["PROMO_NAME"])
        self.promo_code_list.click_action_dropdown_name(data["PROMO_NAME"])
        self.promo_code_list.click_action_delete_name(data["PROMO_NAME"])
        self.promo_code_list.verify_delete_modal()
        self.promo_code_list.confirm_delete_promo()
        self.promo_code_list.search_promo_code(data["PROMO_NAME"])
        self.promo_code_list.verify_no_promo_codes_found()
    
    
        

