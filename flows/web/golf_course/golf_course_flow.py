from pages.web.dashboard.dashboard_page import DashboardPage
from pages.web.dashboard.sidemenu_page import SidemenuPage
from pages.web.golf_course.golf_course_page import GolfCoursePage
from pages.web.golf_course.unavailability_list_page import UnavailabilityListPage
from pages.web.golf_course.create_new_golf_course_page import CreateNewGolfCoursePage
from flows.web.base_flow import BaseFlow


class GolfCourseFlow(BaseFlow):

    def __init__(
        self,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        golf_course: GolfCoursePage,
        unavailability: UnavailabilityListPage,
        create_golf_course: CreateNewGolfCoursePage,
    ):
        self.dashboard = dashboard
        self.sidemenu = sidemenu
        self.golf_course = golf_course
        self.unavailability = unavailability
        self.create_golf_course = create_golf_course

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
    def fill_driving_range_photos(self, data):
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
    
    def configure_driving_range_published_rate(self, data):
        self.create_golf_course.select_pricing_type(data["DRIVING_PRICING_TYPE"])
        if data["DRIVING_PRICING_TYPE"] == "Ball-based":
            if data["IS_DRIVING_PRICING_SCHEME"]:
                self.create_golf_course.toggle_pricing_schemes()
                
            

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
