from flows.web.base_flow import BaseFlow
from pages.ios.featured_promos_ios_page import FeaturedPromosIOSPage


class FeaturedPromoIOSFlow(BaseFlow):
    """Orchestrates the iOS half of a web→mobile cross-check: open the app's
    featured-promos screen and confirm a promo created on the admin panel shows.

    Skeleton — login handling and tab selection depend on the real app; wire
    them once the iOS locators are filled in.
    """

    def __init__(self, featured_promos_ios: FeaturedPromosIOSPage):
        self.featured_promos_ios = featured_promos_ios

    # ── Public entrypoints ────────────────────────────────────────────────────────

    def login_and_open_featured(self, email: str = None, password: str = None):
        # TODO: skip login if the app build keeps a signed-in session.
        if email and password:
            self.featured_promos_ios.login(email, password)
        self.featured_promos_ios.open_featured_promos()

    def verify_promo_visible(self, promo_name: str, tab_name: str = None):
        if tab_name:
            self.featured_promos_ios.select_tab(tab_name)
        self.featured_promos_ios.verify_promo_visible(promo_name)
