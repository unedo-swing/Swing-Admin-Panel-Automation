from SWING_ADMIN_PANEL.pages.base_page import BasePage
from SWING_ADMIN_PANEL.locators.sidemenu_locators import SidemenuLocators


class SidemenuPage(BasePage):

    def click_dashboard(self):
        self.click(SidemenuLocators.menu_dashboard)
        self.step("Click Dashboard Menu")

    def click_online_bookings(self):
        self.click(SidemenuLocators.menu_online_bookings)
        self.step("Click Online Bookings Menu")

    def click_golf_courses(self):
        self.click(SidemenuLocators.menu_golf_courses)
        self.step("Click Golf Courses Menu")

    def click_tournaments(self):
        self.click(SidemenuLocators.menu_tournaments)
        self.step("Click Tournaments Menu")

    def click_swing_pass(self):
        self.click(SidemenuLocators.menu_swing_pass)
        self.step("Click Swing Pass Menu")

    def click_swing_credits(self):
        self.click(SidemenuLocators.menu_swing_credits)
        self.step("Click Swing Credits Menu")

    def click_published_rates(self):
        self.click(SidemenuLocators.menu_published_rates)
        self.step("Click Published Rates & Quotas Menu")

    def click_players(self):
        self.click(SidemenuLocators.menu_players)
        self.step("Click Players Menu")

    def click_marketing(self):
        self.click(SidemenuLocators.menu_marketing)
        self.step("Click Marketing Menu")

    def click_access_management(self):
        self.click(SidemenuLocators.menu_access_management)
        self.step("Click Access Management Menu")

    def verify_active_menu(self, menu_name: str):
        self.expect_text_contains(SidemenuLocators.span_active_menu, menu_name)
        self.step(f"Verify Active Menu: {menu_name}")

    def verify_badge_new_on_menu(self, menu_name: str):
        self.expect_visible(SidemenuLocators.badge_new_on_menu % menu_name)
        self.step(f"Verify 'New' Badge on Menu: {menu_name}")
