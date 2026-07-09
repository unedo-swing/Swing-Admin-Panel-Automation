from pages.web.login.login_page import LoginPage
from pages.web.dashboard.dashboard_page import DashboardPage
from pages.web.dashboard.sidemenu_page import SidemenuPage
from pages.web.marketing.side_menu_marketing_page import SideMenuMarketingPage
from pages.web.marketing.featured_promos_page import FeaturedPromosPage
from flows.web.base_flow import BaseFlow

class FeaturedPromoFlow(BaseFlow):
    def __init__(
        self,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        side_menu: SideMenuMarketingPage,
        featured_promo: FeaturedPromosPage
    ):
        self.dashboard = dashboard
        self.sidemenu = sidemenu
        self.side_menu = side_menu
        self.featured_promo = featured_promo
        
    
    def open_menu_featured_promo(self, data):
        self.dashboard.click_hamburger_menu()
        self.sidemenu.click_marketing()
        self.side_menu.click_featured_promos()
        self.featured_promo.wait_until_loaded(data["PROMO_TYPE"])
    
    
    def set_featured_promo_golf_course(self, data):
        self.featured_promo.click_tab(data["PROMO_TYPE"])
        self.featured_promo.find_promo_code(data["GOLF_COURSE"])
        self.featured_promo.click_golf_course_cell(data["GOLF_COURSE"])
        self.featured_promo.click_add_promo()
        self.featured_promo.search_promo_in_select(data["PROMO_NAME"])
        self.featured_promo.verify_row_by_name(data["PROMO_NAME"])
    
    def set_featured_promo_tournament(self, data):
        self.featured_promo.click_tab(data["PROMO_TYPE"])
        self.featured_promo.find_promo_code(data["TOURNAMENT_NAME"])
        self.featured_promo.click_tournament_cell(data["GOLF_COURSE"])
        self.featured_promo.click_add_promo()
        self.featured_promo.search_promo_in_select(data["PROMO_NAME"])
        self.featured_promo.verify_row_by_name(data["PROMO_NAME"])
    
    def delete_featured_promo_golf_course(self, data):
        self.featured_promo.click_tab(data["PROMO_TYPE"])
        self.featured_promo.find_promo_code(data["GOLF_COURSE"])
        self.featured_promo.click_golf_course_cell(data["GOLF_COURSE"])
        self.featured_promo.click_delete_promo(data["PROMO_NAME"])
        self.featured_promo.verify_row_removed(data["PROMO_NAME"])
    
    def delete_featured_promo_tournament(self, data):
        self.featured_promo.click_tab(data["PROMO_TYPE"])
        self.featured_promo.find_promo_code(data["TOURNAMENT_NAME"])
        self.featured_promo.click_tournament_cell(data["TOURNAMENT_NAME"])
        self.featured_promo.click_delete_promo(data["PROMO_NAME"])
        self.featured_promo.verify_row_removed(data["PROMO_NAME"])
        
    
    
        
        
        