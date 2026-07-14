from pages.ios.base_page import BasePage
from locators.ios.driving_range.book_explore_locators import BookExploreLocators as L


class BookExplorePage(BasePage):
    """Native app — Book & explore driving-range venue list."""

    # ── Header ───────────────────────────────────────────────────────────────────

    def wait_until_loaded(self):
        self.wait_visible(L.title_book_explore_driving_range)
        self.step("iOS: Book & Explore (Driving Range) Loaded")

    def go_back(self):
        self.tap(L.btn_back)
        self.step("iOS: Back from Book & Explore")

    # ── Search / filter ──────────────────────────────────────────────────────────

    def tap_search(self):
        self.tap(L.field_search)
        self.step("iOS: Tap Search")

    def toggle_swing_pass_partners(self):
        self.tap(L.switch_only_swing_pass_partners)
        self.step("iOS: Toggle 'Only Swing Pass partners'")

    def is_swing_pass_filter_on(self) -> bool:
        return self.get_attribute(L.switch_only_swing_pass_partners, "value") == "1"

    # ── Venue list ───────────────────────────────────────────────────────────────

    def open_venue(self, name: str):
        self.tap(L.card_venue % name)
        self.step(f"iOS: Open Venue: {name}")

    def verify_venue_visible(self, name: str):
        self.scroll_to(L.card_venue % name)
        self.expect_visible(L.card_venue % name)
        self.step(f"iOS: Verify Venue Visible: {name}")

    def is_venue_visible(self, name: str, timeout: int = 5) -> bool:
        return self.is_visible(L.card_venue % name, timeout)

    def verify_swing_pass_badge(self, name: str):
        self.scroll_to(L.badge_swing_pass_venue % name)
        self.expect_visible(L.badge_swing_pass_venue % name)
        self.step(f"iOS: Verify Swing Pass Badge: {name}")

    def verify_venue_promo(self, name: str, promo_text: str):
        self.expect_visible(L.promo_venue % (name, promo_text))
        self.step(f"iOS: Verify Venue Promo: {name} → {promo_text}")

    def verify_venue_discount(self, name: str):
        self.expect_visible(L.promo_discount_venue % name)
        self.step(f"iOS: Verify Venue Discount Badge: {name}")

    def verify_venue_cashback(self, name: str):
        self.expect_visible(L.promo_cashback_venue % name)
        self.step(f"iOS: Verify Venue Cashback Badge: {name}")

    def open_venue_by_index(self, index: int):
        self.tap(L.card_venue_by_index % index)
        self.step(f"iOS: Open Venue #{index}")
