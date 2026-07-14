from pages.ios.base_page import BasePage
from locators.ios.home_page.home_page_locatos import HomePageLocators as L


class HomePage(BasePage):
    """Native app — Home screen (the first screen after login)."""

    # ── Load ─────────────────────────────────────────────────────────────────────

    def wait_until_loaded(self):
        self.wait_visible(L.label_greeting)
        self.step("iOS: Home Loaded")

    def verify_greeting(self):
        self.expect_visible(L.label_greeting)
        self.step("iOS: Verify Greeting")

    # ── Header ───────────────────────────────────────────────────────────────────

    def open_menu(self):
        self.tap(L.btn_menu)
        self.step("iOS: Open Menu")

    def tap_search(self):
        self.tap(L.field_search)
        self.step("iOS: Tap Search")

    def open_notifications(self):
        self.tap(L.btn_notification)
        self.step("iOS: Open Notifications")

    # ── Info cards ───────────────────────────────────────────────────────────────

    def open_subscription_card(self):
        self.tap(L.card_subscription)
        self.step("iOS: Open Subscription Card")

    def open_credits_card(self):
        self.tap(L.card_credits)
        self.step("iOS: Open Credits Card")

    # ── Quick actions ────────────────────────────────────────────────────────────

    def book_tee_time(self):
        self.tap(L.menu_book_tee_time)
        self.step("iOS: Book Tee Time")

    def register_events(self):
        self.tap(L.menu_register_events)
        self.step("iOS: Register for Events")

    def book_virtual_golf(self):
        self.tap(L.menu_book_virtual_golf)
        self.step("iOS: Book Virtual Golf")

    def book_driving_range(self):
        self.tap(L.menu_book_driving_range)
        self.step("iOS: Book Driving Range")

    def open_marketplace(self):
        self.tap(L.menu_marketplace)
        self.step("iOS: Open Marketplace")

    # ── Referral ─────────────────────────────────────────────────────────────────

    def open_refer_a_friend(self):
        self.tap(L.btn_refer_a_friend)
        self.step("iOS: Refer a Friend")

    def get_referral_status(self) -> str:
        text = self.get_text(L.label_referral_status)
        self.step("iOS: Read Referral Status")
        return text

    # ── Menu list ────────────────────────────────────────────────────────────────

    def open_whats_new(self):
        self.tap(L.menu_whats_new)
        self.step("iOS: Open What's New")

    def follow_instagram(self):
        self.tap(L.menu_follow_instagram)
        self.step("iOS: Follow on Instagram")

    def request_golf_venue(self):
        self.tap(L.menu_request_golf_venue)
        self.step("iOS: Request a Golf Venue")

    def give_feedback(self):
        self.tap(L.menu_give_feedback)
        self.step("iOS: Give Feedback")

    def contact_support(self):
        self.tap(L.menu_contact_support)
        self.step("iOS: Contact Support")

    # ── Bottom navigation ────────────────────────────────────────────────────────

    def go_home(self):
        self.tap(L.tab_home)
        self.step("iOS: Tab Home")

    def go_activity(self):
        self.tap(L.tab_activity)
        self.step("iOS: Tab Activity")

    def go_account(self):
        self.tap(L.tab_account)
        self.step("iOS: Tab Account")
