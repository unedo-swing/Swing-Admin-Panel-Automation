from pages.web.login.login_page import LoginPage
from pages.web.dashboard.dashboard_page import DashboardPage
from flows.web.base_flow import BaseFlow
from config import *

class LoginFlow(BaseFlow):
    def __init__(self, 
            login: LoginPage, 
            dashboard: DashboardPage
    ):
        self.login = login
        self.dashboard = dashboard
    
    
    def login_admin_panel(self):
        self.login.wait_until_loaded()
        self.login.enter_email(ADMIN_EMAIL)
        self.login.enter_password(ADMIN_PASSWORD)
        self.login.click_login()
        self.dashboard.wait_until_loaded()