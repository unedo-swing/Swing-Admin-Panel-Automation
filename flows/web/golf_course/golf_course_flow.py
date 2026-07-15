from pages.web.dashboard.dashboard_page import DashboardPage
from pages.web.dashboard.sidemenu_page import SidemenuPage
from pages.web.golf_course.golf_course_page import GolfCoursePage
from pages.web.golf_course.unavailability_list_page import UnavailabilityListPage
from pages.web.golf_course.create_new_golf_course_page import CreateNewGolfCoursePage
from flows.web.base_flow import BaseFlow
from helpers.excel_helper import ExcelHelper

# Child sheets joined to CREATE_GOLF_COURSE on TC_ID — one row per repeated item.
SHEET_PRICING_SCHEME = "CGC_PRICING_SCHEME"
SHEET_CANCELLATION   = "CGC_CANCELLATION"
SHEET_RESCHEDULE     = "CGC_RESCHEDULE"


class GolfCourseFlow(BaseFlow):

    def __init__(
        self,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        golf_course: GolfCoursePage,
        unavailability: UnavailabilityListPage,
        create_golf_course: CreateNewGolfCoursePage,
        excel: ExcelHelper = None,
    ):
        self.dashboard = dashboard
        self.sidemenu = sidemenu
        self.golf_course = golf_course
        self.unavailability = unavailability
        self.create_golf_course = create_golf_course
        self.excel = excel

    def _child_rows(self, sheet: str, data) -> list:
        """Rows of a TC_ID-joined child sheet, in sheet order. Empty when the
        flow was built without an ExcelHelper or the sheet has no matching rows."""
        if self.excel is None:
            return []
        return self.excel.get_rows_by_tc_id(sheet, data["TC_ID"])

    # ══════════════════════════════════════════════════════════════════════════
    # Navigation
    # ══════════════════════════════════════════════════════════════════════════

    def open_golf_courses_page(self):
        self.dashboard.click_hamburger_menu()
        self.sidemenu.click_golf_courses()
        self.golf_course.wait_until_loaded()
        self.golf_course.verify_page_title()

    # ══════════════════════════════════════════════════════════════════════════
    # List: search / verify / paginate
    # ══════════════════════════════════════════════════════════════════════════

    def search_and_verify_course(self, data):
        self.golf_course.search_golf_course(data["GOLF_COURSE"])
        self.golf_course.verify_row_by_name(data["GOLF_COURSE"])

    def verify_course_details(self, data):
        self.golf_course.verify_course_name(data["GOLF_COURSE"])
        self.golf_course.verify_course_url(data["GOLF_COURSE"], data["URL"])
        self.golf_course.verify_course_status(data["GOLF_COURSE"], data["ONLINE_STATUS"])

    def open_modify_golf_course(self, data):
        self.golf_course.search_golf_course(data["GOLF_COURSE"])
        self.golf_course.click_modify_golf_course(data["GOLF_COURSE"])

    # ══════════════════════════════════════════════════════════════════════════
    # Unavailability schedule
    # ══════════════════════════════════════════════════════════════════════════

    def open_unavailability_list(self):
        self.golf_course.click_unavailability_schedule()
        self.golf_course.click_see_unavailability_list()
        self.unavailability.verify_list_modal()

    def open_set_new_unavailability(self):
        self.golf_course.click_unavailability_schedule()
        self.golf_course.click_set_new_unavailability()
        self.unavailability.verify_set_modal()

    def set_new_unavailability(self, data):
        if data["UNAVAILABILITY_LIST_TYPE"] == "Driving range":
            self.unavailability.click_tab_driving_ranges_virtual_golfs()
            self.unavailability.select_location(data["GOLF_COURSE"])
            self.unavailability.select_bay_type(data["BAY_TYPE"])
            self.unavailability.set_start_date(data["START_DATE"])
            self.unavailability.set_end_date(data["END_DATE"])
            self.unavailability.set_start_time(data["START_TIME"])
            self.unavailability.set_end_time(data["END_TIME"])
            self.unavailability.fill_message(data["MESSAGE"])
        elif data["UNAVAILABILITY_LIST_TYPE"] == "Tee time":
            self.unavailability.click_tab_golf_courses_tee_times()
            self.unavailability.select_location(data["GOLF_COURSE"])
            self.unavailability.set_start_date(data["START_DATE"])
            self.unavailability.set_end_date(data["END_DATE"])
            time_ranges = data["TIME_SLOT_DAY"].split(",") + data["TIME_SLOT_NIGHT"].split(",")
            for time_range in time_ranges:
                self.unavailability.toggle_tee_time_slot(time_range)
            self.unavailability.fill_message(data["MESSAGE"])
            
        else:
            print("Nothin comes!")
        
     
    def save_new_unavailability_list(self, index: int = 1):
        self.unavailability.click_save()
        self.verify_unavailability_entry(index)

    def verify_unavailability_entry(self, index: int = 1):
        self.unavailability.verify_entry(index)
        self.unavailability.get_entry_course_name(index)
        self.unavailability.get_entry_date_range(index)
        self.unavailability.get_entry_time_range(index)
        self.unavailability.close_list_modal()

    # ══════════════════════════════════════════════════════════════════════════
    # Add new golf course — wizard
    # ══════════════════════════════════════════════════════════════════════════

    def open_create_new_golf_course(self):
        self.golf_course.click_add_new_golf_course()
        self.create_golf_course.verify_loaded()

    # ── Golf course profile ──────────────────────────────────────────────────────

    def fill_golf_course_profile(self, data):
        self.create_golf_course.verify_profile_heading()
        self.create_golf_course.fill_course_name(data["GOLF_COURSE_NAME"])
        if not data["IS_DRIVING_RANGE"]:
            self.create_golf_course.toggle_driving_range_service()
        if data["IS_SHOW_DRIVING_RANGE"]:
            self.create_golf_course.toggle_show_driving_range()
        
        if data["IS_TEE_TIME"]:
            self.create_golf_course.toggle_tee_time_service()
        if data["IS_SHOW_TEE_TIME"]:
            self.create_golf_course.toggle_show_driving_range()
            
        if data["IS_VIRTUAL_TAG"]:
            self.create_golf_course.toggle_virtual_tag()
        self.create_golf_course.select_timezone(data["TIMEZONE"])
        self.add_location(data)
        self.set_online_status(data)
        self.add_root_account(data)

    def add_location(self, data):
        self.create_golf_course.click_add_location()
        self.create_golf_course.verify_edit_location_modal()
        self.create_golf_course.search_location(data["ADDRESS"])
        self.create_golf_course.click_confirm_location_pin()
        self.create_golf_course.fill_street(data["STREET"])
        self.create_golf_course.select_city(data["CITY"])
        self.create_golf_course.fill_zip_code(data["ZIP_CODE"])
        self.create_golf_course.click_finish_save_location()

    def set_online_status(self, data):
        self.create_golf_course.select_online_status(data["ONLINE_STATUS"])

    def add_root_account(self, data):
        self.create_golf_course.click_add_root_account()
        self.create_golf_course.fill_root_account_first_name(data["ROOT_FIRST_NAME"])
        self.create_golf_course.fill_root_account_last_name(data["ROOT_LAST_NAME"])
        self.create_golf_course.fill_root_account_email(data["ROOT_EMAIL"])
        self.create_golf_course.fill_root_account_password(data["ROOT_PASSWORD"])

    # ── Driving range settings ───────────────────────────────────────────────────
    def configure_driving_range_photos(self, data):
        self.create_golf_course.nav_driving_range_photos()
        self.create_golf_course.fill_about_driving_range(data["ABOUT_DRIVING_RANGE"])
        self.create_golf_course.upload_cover_photo(data["COVER_PHOTO_DRIVING_RANGE"])
        self.create_golf_course.upload_photo_slot(data["PHOTO_DRIVING_RANGE"])
        self.create_golf_course.add_keyword_driving_range(data["KEYWORD_DRIVING_RANGE"])
        
    
    def configure_driving_range_settings(self, data):
        self.create_golf_course.nav_driving_range_settings()
        self.create_golf_course.select_bay_settings(data["BAY_SETTINGS"])
        if data["IS_ENABLE_BAY_PROFILE"]:
            self.create_golf_course.toggle_bay_profile()
            self.create_golf_course.fill_bay_description()
            self.create_golf_course.upload_bay_photo(data["PHOTO_BAY"])
        self.create_golf_course.fill_bay_type_name(data["BAY_TYPE_NAME"])
        self.create_golf_course.set_operational_time_start(data["DR_OPERATIONAL_TIME_START"])
        self.create_golf_course.set_operational_time_end(data["DR_OPERATIONAL_TIME_END"])
        self.create_golf_course.fill_time_interval(data["DR_OPERATIONAL_INTERVAL"])
        self.create_golf_course.fill_number_of_bays(data["NUMBER_OF_BAYS"])
        self.configure_driving_range_published_rate(data)
        
        if data["BAY_LIMIT"]:
            self.create_golf_course.toggle_bay_limit()
            self.create_golf_course.fill_bay_limit_value(data["BAY_LIMIT"])
        
        if data["EARLIEST_BOOKING_TIME"]:
            self.create_golf_course.toggle_earliest_booking_dr()
            self.create_golf_course.fill_earliest_booking_days(data["EARLIEST_BOOKING_TIME"])
            self.create_golf_course.select_earlist_booking_type(data["EARLIEST_BOOKING_TYPE"])
        
        if data["NUMBER_OF_BOOKING_LIMIT"]:
            self.create_golf_course.toggle_bookings_limit()
            self.create_golf_course.fill_bookings_limit_value(data["NUMBER_OF_BOOKING_LIMIT"])

        if data["AGREE_TERMS_CONDITION"]:
            self.create_golf_course.toggle_agree_terms()
        
        if data["POST_PAYMENT_DISCLAIMER"]:
            self.create_golf_course.toggle_post_payment_disclaimer()
            self.create_golf_course.fill_disclaimer(data["POST_PAYMENT_DISCLAIMER"])
        
        self.create_golf_course.fill_terms(data["DRIVING_TERMS_CONDITION"])
        self.configure_cancellations_reschedules(data)

    
    def configure_driving_range_published_rate(self, data):
        self.create_golf_course.select_pricing_type(data["DRIVING_PRICING_TYPE"])
        if data["DRIVING_PRICING_TYPE"] == "Ball-based":
            self.configure_driving_pricing_scheme(data)
            self.configure_driving_ball_set(data)
            self.create_golf_course.fill_minimum_ball_amount(data["DRIVING_MINIMUM_BALL_AMOUNT"])
            self.create_golf_course.fill_maximum_ball_amount(data["DRIVING_MAXIMUM_BALL_AMOUNT"])
        elif data["DRIVING_PRICING_TYPE"] == "Time-based":
            self.configure_driving_pricing_scheme(data)
            self.configure_driving_time_set(data)
    
    def configure_driving_pricing_scheme(self, data):
        """Pricing schemes come from CGC_PRICING_SCHEME (joined on TC_ID).
        No rows for this TC_ID means schemes stay switched off."""
        schemes = self._child_rows(SHEET_PRICING_SCHEME, data)
        if not schemes:
            return
        if len(schemes) > 1:
            raise NotImplementedError(
                f"{len(schemes)} pricing schemes given for {data['TC_ID']}, but the scheme "
                "name/time inputs have no per-scheme locator and BasePage always targets "
                ".first — extra schemes would silently overwrite the first one. Add indexed "
                "locators before using more than one row per TC_ID."
            )

        self.create_golf_course.toggle_pricing_schemes()
        scheme = schemes[0]
        self.create_golf_course.fill_pricing_scheme_name(scheme["SCHEME_NAME"])
        self.create_golf_course.set_scheme_time_start(scheme["TIME_START"])
        self.create_golf_course.set_scheme_time_end(scheme["TIME_END"])
        for day in scheme["DAYS_ACTIVE"].split(","):
            self.create_golf_course.toggle_scheme_day(day)
    
    def configure_driving_ball_set(self, data):
        ball_sets = data["BALL_SET_CONFIG"].split(",")
        for ball_set in ball_sets:
            list_ball_set = ball_set.split(":")
            ball = list_ball_set[0]
            price = list_ball_set[1]
            self.create_golf_course.click_add_ball_set()
            self.create_golf_course.fill_ball_set_amount(ball)
            self.create_golf_course.fill_ball_set_price(ball)

    def configure_driving_time_set(self, data):
        time_sets = data["TIME_SET_CONFIG"].split(",")
        for time_set in time_sets:
            list_time_set = time_set.split(":")
            self.create_golf_course.click_add_time_set()
            self.create_golf_course.fill_time_slot_price(list_time_set[0], list_time_set[1])

    def configure_cancellations_reschedules(self, data):
        """Extra conditions come from CGC_CANCELLATION / CGC_RESCHEDULE (joined on
        TC_ID); the default row and the section toggles stay on the main sheet."""
        if not data["ALLOW_CANCELLATION"]:
            self.create_golf_course.toggle_allow_cancellation()
        else:
            self.create_golf_course.fill_default_cancellation_refund(data["CANCELLATION_DEFAULT_REFUND"])
            self.create_golf_course.select_default_cancellation_promo_status(data["CANCELLATION_DEFAULT_PROMO_STATUS"])

            for i, condition in enumerate(self._child_rows(SHEET_CANCELLATION, data), start=1):
                self.create_golf_course.click_add_cancellation_condition()
                self.create_golf_course.fill_cancellation_condition_duration(condition["DURATION"], index=i)
                self.create_golf_course.open_cancellation_duration_unit(index=i)
                self.create_golf_course.select_duration_unit(condition["DURATION_UNIT"])
                # index+1: the default row owns the first refund_percentage input.
                self.create_golf_course.fill_cancellation_condition_refund(condition["REFUND"], index=i + 1)

        if not data["ALLOW_RESCHEDULE"]:
            self.create_golf_course.toggle_allow_reschedule()
        else:
            self.create_golf_course.select_default_reschedule_status(data["RESCHEDULE_DEFAULT_STATUS"])
            self.create_golf_course.fill_default_reschedule_charge(data["RESCHEDULE_DEFAULT_CHARGE"])

            for i, condition in enumerate(self._child_rows(SHEET_RESCHEDULE, data), start=1):
                self.create_golf_course.click_add_reschedule_condition()
                self.create_golf_course.fill_reschedule_condition_duration(condition["DURATION"], index=i)
                self.create_golf_course.open_duration_unit_trigger(index=i)
                self.create_golf_course.select_duration_unit(condition["DURATION_UNIT"])
                # index+1: the default row owns the first charge_fee input.
                self.create_golf_course.fill_reschedule_condition_charge(condition["CHARGE"], index=i + 1)

    def configure_rentals_add_ons_driving_range(self, data):
        self.create_golf_course.nav_rentals_addons()
        rentals = data["RENTALS_ADDONS_CONFIG"].split(",")
        for index, rental in enumerate(rentals, start=1):
            name, amount = rental.split(":")
            if index > 1:
                self.create_golf_course.click_add_rental()
            self.create_golf_course.fill_rental_name(name, index=index)
            self.create_golf_course.fill_rental_amount(amount, index=index)

    # ── Tee time profile / settings ──────────────────────────────────────────────

    def fill_tee_time_profile(self, data):
        self.create_golf_course.nav_tee_time_profile()
        self.create_golf_course.fill_about_tee_time(data["ABOUT_TEE_TIME"])
        self.create_golf_course.fill_number_of_holes(data["NUMBER_OF_HOLES"])
        self.create_golf_course.fill_par(data["PAR"])
        self.create_golf_course.fill_length(data["LENGTH"])

    def configure_tee_time_settings(self, data):
        self.create_golf_course.nav_tee_time_settings()
        self.create_golf_course.set_daytime_start(data["TT_DAY_START_HH"], data["TT_DAY_START_MM"])
        self.create_golf_course.set_daytime_end(data["TT_DAY_END_HH"], data["TT_DAY_END_MM"])
        self.create_golf_course.fill_daytime_interval(data["TT_DAY_INTERVAL"])

    def add_tee_time_addon(self, data):
        self.create_golf_course.nav_tee_time_addons()
        self.create_golf_course.fill_tt_addon_name(data["ADDON_NAME"])
        self.create_golf_course.fill_tt_addon_amount(data["ADDON_AMOUNT"])
        self.create_golf_course.toggle_included_in_price(data["INCLUDED_IN_PRICE"])

    # ── Wizard navigation ────────────────────────────────────────────────────────

    def continue_step(self):
        self.create_golf_course.click_continue()

    def previous_step(self):
        self.create_golf_course.click_previous()
    
    def save_golf_course(self, data):
        self.create_golf_course.click_save_golf_course()
        self.search_and_verify_course(data)

    # ══════════════════════════════════════════════════════════════════════════
    # Full create scenario — golf course WITH driving range + tee time
    # ══════════════════════════════════════════════════════════════════════════

    def create_golf_course_with_driving_range_and_tee_time(self, data):
        """Create a golf course, filling only the services enabled in the row:
        ENABLE_DRIVING_RANGE → driving-range section, ENABLE_TEE_TIME → tee-time
        section, both → both."""
        driving_range = self._enabled(data.get("ENABLE_DRIVING_RANGE"))
        tee_time      = self._enabled(data.get("ENABLE_TEE_TIME"))

        self.open_create_new_golf_course()

        # 1. Golf course profile (enables the chosen services) + location + access
        self.fill_golf_course_profile(data)
        self.add_location(data)
        self.set_online_status(data)
        self.add_root_account(data)
        self.continue_step()

        # 2. Driving range — only when enabled
        if driving_range:
            self.configure_driving_range_settings(data)

        # 3. Tee time — only when enabled
        if tee_time:
            self.fill_tee_time_profile(data)
            self.configure_tee_time_settings(data)
            self.add_tee_time_addon(data)

        # 4. Save + confirm it shows in the golf-courses list
        self.save_golf_course(data)

    # ══════════════════════════════════════════════════════════════════════════
    # Full create scenario — golf course WITH driving range only
    # ══════════════════════════════════════════════════════════════════════════

    def create_golf_course_with_driving_range_only(self, data):
        """Create a golf course offering the driving range service only — the
        tee-time sections are never touched. IS_TEE_TIME / IS_SHOW_TEE_TIME must
        be blank in the data row: any non-empty value (including "FALSE") reads
        as truthy and would switch the tee-time service on."""
        self.open_create_new_golf_course()

        # 1. Golf course profile — also covers location, online status, root account
        self.fill_golf_course_profile(data)
        self.continue_step()

        # 2. Driving range photos + keywords
        self.fill_driving_range_photos(data)

        # 3. Driving range settings, then the cancellation & reschedule rules that
        #    sit at the bottom of that same page
        self.configure_driving_range_settings(data)
        self.configure_cancellations_reschedules(data)

        # 4. Rentals & add-ons
        self.configure_rentals_add_ons_driving_range(data)

        # 5. Save + confirm it shows in the golf-courses list
        self.save_golf_course(data)
