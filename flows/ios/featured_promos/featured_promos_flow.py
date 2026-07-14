from pages.ios.featured_promos.featured_promos_page import FeaturedPromosPage
from flows.ios.base_flow import BaseFlow

class FeaturedPromosFlow(BaseFlow):
    def __init__(
        self,
        featured_promo: FeaturedPromosPage
    ):
        super().__init__()
        self.featured_promo = featured_promo
        
    
    def verify_visible_featured_promo(self, data):
        self.featured_promo.wait_until_loaded()
        self.featured_promo.verify_promo_visible(data["PROMO_NAME"])