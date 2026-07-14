from flows.ios.base_flow import BaseFlow
from pages.ios.home_page.home_page import HomePage
from pages.ios.tee_time.book_explore_page import BookExplorePage
from pages.ios.tee_time.search_tee_time_page import SearchTeeTimePage
from pages.ios.tee_time.golf_course_details_page import GolfCourseDetailsPage


class TeeTimeFlow(BaseFlow):
    def __init__(
        self,
        home_page: HomePage,
        book_explore_page: BookExplorePage,
        search_tee_time_page: SearchTeeTimePage,
        golf_course_details_page: GolfCourseDetailsPage,
    ):
        super().__init__()
        self.home_page = home_page
        self.book_explore_page = book_explore_page
        self.search_tee_time_page = search_tee_time_page
        self.golf_course_details_page = golf_course_details_page
    
    def open_book_explore_page(self):
        self.home_page.go_home()
        self.home_page.wait_until_loaded()
        self.home_page.book_tee_time()
        self.book_explore_page.wait_until_loaded()
    
    def open_golf_couse_details(self, data):
        self.open_book_explore_page()
        self.book_explore_page.tap_search()
        self.search_tee_time_page.search(data["GOLF_COURSE"])
        self.search_tee_time_page.open_result_venue(data["GOLF_COURSE"])
        self.golf_course_details_page.wait_until_loaded()
        self.golf_course_details_page.verify_venue_name(data["GOLF_COURSE"])
    
    def verify_time_slot_disable(self, data):
        counter = 0
        date_labels = self.golf_course_details_page.calendar_date_labels(
            data["START_DATE"], data["END_DATE"]
        )
        for date_label in date_labels:
            if counter > 0:
                self.golf_course_details_page.swipe_down()
            self.golf_course_details_page.open_calendar(data["GOLF_COURSE"])
            self.golf_course_details_page.select_calendar_date(date_label)
            self.golf_course_details_page.verify_maintenance_notice(data["MESSAGE"])
            self.golf_course_details_page.select_day_session()
            self.golf_course_details_page.verify_slots_disabled(data["TIME_SLOT_DAY"])
            self.golf_course_details_page.select_night_session()
            self.golf_course_details_page.verify_slots_disabled(data["TIME_SLOT_NIGHT"])
            counter += 1
            
    
    def see_all_featured_promo(self, data):
        self.open_golf_couse_details(data)
        self.golf_course_details_page.see_all_promos()
    
    