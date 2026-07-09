from pages.web.dashboard.dashboard_page import DashboardPage
from pages.web.login.login_page import LoginPage

class DashboardFlow:
    def __init__(
        self,
        dashboard: DashboardPage,
        login: LoginPage
    ):
        self.dashboard = dashboard
        self.login = login
    
    def logout(self):
        self.dashboard.click_avatar_drop_down()
        self.dashboard.click_log_out()
        self.login.wait_until_loaded()
    
    