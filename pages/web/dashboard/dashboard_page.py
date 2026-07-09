from pages.web.base_page import BasePage
from locators.web.dashboard.dashboard_locators import DashboardLocators


class DashboardPage(BasePage):

    def wait_until_loaded(self, timeout: int = 15_000):
        self.wait_visible(DashboardLocators.title_dashboard_swing, timeout)
        self.step("Verify Dashboard Page Loaded")

    def verify_dashboard_title(self):
        self.expect_visible(DashboardLocators.title_dashboard_swing)
        self.step("Verify Dashboard Title - Swing Golf Dashboard")

    def verify_page_elements(self):
        self.expect_visible(DashboardLocators.title_dashboard_swing)
        self.expect_visible(DashboardLocators.p_dashboard)
        self.step("Verify Dashboard Page Elements Visible")

    def click_hamburger_menu(self):
        self.click(DashboardLocators.button_hamburg)
        self.step("Click Hamburger Menu - Open Sidebar")
    
    def click_avatar_drop_down(self):
        self.click(DashboardLocators.user_avatar_dropdown)
        self.step("Click Avatar Profile")
    
    def click_log_out(self):
        self.click(DashboardLocators.logout_btn)
        self.step("Click Log out")
