from flows.ios.base_flow import BaseFlow
from pages.ios.home_page.home_page import HomePage
from pages.ios.driving_range.book_explore_page import BookExplorePage
from pages.ios.driving_range.search_driving_range_page import SearchDrivingRangePage
from pages.ios.driving_range.driving_range_details_page import DrivingRangeDetailsPage


class DrivingRangeFlow(BaseFlow):

    def __init__(
        self,
        home_page: HomePage,
        book_explore_page: BookExplorePage,
        search_page: SearchDrivingRangePage,
        details_page: DrivingRangeDetailsPage,
    ):
        super().__init__()
        self.home_page = home_page
        self.book_explore_page = book_explore_page
        self.search_page = search_page
        self.details_page = details_page

    # ── Steps ────────────────────────────────────────────────────────────────────

    def open_book_explore_page(self):
        self.home_page.go_home()
        self.home_page.wait_until_loaded()
        self.home_page.book_driving_range()
        self.book_explore_page.wait_until_loaded()

    def search_driving_range(self, data):
        self.book_explore_page.tap_search()
        self.search_page.search(data["GOLF_COURSE"])
        self.search_page.open_result_venue(data["GOLF_COURSE"])
        self.details_page.wait_until_loaded()
        self.details_page.verify_venue_name(data["GOLF_COURSE"])

    def verify_time_duration_closed(self):
        self.details_page.verify_time_duration_closed()

    def verify_time_slot_disable(self, data):
        counter = 0
        date_labels = self.details_page.calendar_date_labels(
            data["START_DATE"], data["END_DATE"]
        )
        for date_label in date_labels:
            if counter > 0:
                self.details_page.swipe_down()
            self.details_page.open_calendar(data["GOLF_COURSE"])
            self.details_page.select_calendar_date(date_label)
            self.details_page.select_bay_type(data["BAY_TYPE"])
            self.details_page.verify_message_unavailability(data["MESSAGE"])
            self.details_page.verify_disabled_range(
                data["START_TIME"], data["END_TIME"], interval_min=60
            )
            counter += 1
        
    
    def verify_slot_time_disabled(self, data):
        self.details_page.verify_slot_boundary(
            data["START_TIME"], data["END_TIME"], boundary_min=60
        )

    def verify_slot_disabled(self, time_text: str):
        self.details_page.verify_slot_disabled(time_text)
