from SWING_ADMIN_PANEL.pages.base_page import BasePage
from SWING_ADMIN_PANEL.locators.marketing.side_menu_marketing_locators import SideMenuMarketingLocators


class SideMenuMarketingPage(BasePage):

    def click_promo_codes(self):
        self.click(SideMenuMarketingLocators.marketing_menu_promo_codes)
        self.step("Click Promo Codes Menu")

    def click_promo_code_list(self):
        self.click(SideMenuMarketingLocators.marketing_menu_promo_code_list)
        self.step("Click Promo Code List Sub-Menu")

    def click_promo_code_category(self):
        self.click(SideMenuMarketingLocators.marketing_menu_promo_code_category)
        self.step("Click Promo Code Category Sub-Menu")

    def click_campaigns(self):
        self.click(SideMenuMarketingLocators.marketing_menu_campaigns)
        self.step("Click Campaigns Sub-Menu")

    def click_promotional_banners(self):
        self.click(SideMenuMarketingLocators.marketing_menu_promotional_banners)
        self.step("Click Promotional Banners Sub-Menu")

    def click_affiliate_codes(self):
        self.click(SideMenuMarketingLocators.marketing_menu_affiliate_codes)
        self.step("Click Affiliate Codes Sub-Menu")

    def click_featured_promos(self):
        self.click(SideMenuMarketingLocators.marketing_menu_featured_promos)
        self.step("Click Featured Promos Sub-Menu")

    def click_go_show_form(self):
        self.click(SideMenuMarketingLocators.marketing_menu_go_show_form)
        self.step("Click Go-show Form Sub-Menu")

    def click_notification(self):
        self.click(SideMenuMarketingLocators.marketing_menu_notification)
        self.step("Click Notification Sub-Menu")

    def click_post_payment_upsell(self):
        self.click(SideMenuMarketingLocators.marketing_menu_post_payment_upsell)
        self.step("Click Post-payment Upsell Sub-Menu")
