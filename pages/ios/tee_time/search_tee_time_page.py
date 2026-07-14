from pages.ios.base_page import BasePage
from locators.ios.tee_time.search_tee_time_locators import SearchTeeTimeLocators as L


class SearchTeeTimePage(BasePage):
    """Native app — Search screen for tee-time golf courses."""

    # ── Header / search ──────────────────────────────────────────────────────────

    def go_back(self):
        self.tap(L.btn_back)
        self.step("iOS: Back from Search")

    def search(self, keyword: str):
        self.type(L.field_search, keyword)
        self.press_return()
        self.step(f"iOS: Search: {keyword}")

    # ── Recent searches ──────────────────────────────────────────────────────────

    def verify_recent_searches_visible(self):
        self.expect_visible(L.label_your_recent_searches)
        self.step("iOS: Verify Recent Searches")

    def tap_recent_search(self, name: str):
        self.tap(L.item_recent_search % name)
        self.step(f"iOS: Tap Recent Search: {name}")

    def tap_first_recent_search(self):
        self.tap(L.item_recent_search_first)
        self.step("iOS: Tap First Recent Search")

    # ── Results ──────────────────────────────────────────────────────────────────

    def get_result_count_text(self) -> str:
        text = self.get_text(L.label_result_count)
        self.step("iOS: Read Result Count")
        return text

    def verify_result_contains(self, keyword: str):
        self.expect_visible(L.label_result_count_by_keyword % keyword)
        self.step(f"iOS: Verify Results Contain: {keyword}")

    def open_result_venue(self, name: str):
        self.tap(L.card_result_venue % name)
        self.step(f"iOS: Open Result Venue: {name}")

    def verify_venue_visible(self, name: str):
        self.scroll_to(L.card_result_venue % name)
        self.expect_visible(L.card_result_venue % name)
        self.step(f"iOS: Verify Venue Visible: {name}")

    def is_venue_visible(self, name: str, timeout: int = 5) -> bool:
        return self.is_visible(L.card_result_venue % name, timeout)
