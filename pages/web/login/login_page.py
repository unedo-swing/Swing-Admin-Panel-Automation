from pages.web.base_page import BasePage
from locators.web.login.login_locators import LoginLocators
from locators.web.dashboard.dashboard_locators import DashboardLocators


class LoginPage(BasePage):

    def wait_until_loaded(self, timeout: int = 15_000):
        self.wait_visible(LoginLocators.input_email, timeout)
        self.step("Verify Login Page Loaded")

    def enter_email(self, email: str):
        self.fill(LoginLocators.input_email, email)
        self.step(f"Enter Email: {email}")

    def enter_password(self, password: str):
        self.fill(LoginLocators.input_password, password)
        self.step("Enter Password")

    def click_login(self):
        self.click(LoginLocators.button_login)
        self.step("Click Login - MASUK")

    def click_login_to_partner(self):
        self.click(LoginLocators.button_login_to_partner)
        self.step("Click MASUK KE PARTNER")

    def verify_login_success(self, timeout: int = 15_000):
        self.wait_visible(DashboardLocators.title_dashboard_swing, timeout)
        self.step("Verify Login Success - Dashboard Loaded")
