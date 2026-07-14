from pages.ios.base_page import BasePage
from locators.ios.featured_promos.featured_promos_locators import FeaturedPromosLocators as L


class FeaturedPromosPage(BasePage):
    """Native app — Featured promos screen. Used to cross-check that a promo
    set featured on the admin panel (web) shows up in the app."""

    # ── Header ───────────────────────────────────────────────────────────────────

    def wait_until_loaded(self):
        self.wait_visible(L.title_featured_promos)
        self.step("iOS: Featured Promos Loaded")

    def go_back(self):
        self.tap(L.btn_back)
        self.step("iOS: Back from Featured Promos")

    def verify_auto_claim_banner(self):
        self.expect_visible(L.banner_auto_claim_info)
        self.step("iOS: Verify Auto-claim Banner")

    # ── Promo cards ──────────────────────────────────────────────────────────────

    def open_promo(self, name: str):
        self.tap(L.card_promo % name)
        self.step(f"iOS: Open Promo: {name}")

    def verify_promo_visible(self, name: str):
        self.scroll_to(L.card_promo % name)
        self.expect_visible(L.card_promo % name)
        self.step(f"iOS: Verify Promo Visible: {name}")

    def is_promo_visible(self, name: str, timeout: int = 5) -> bool:
        return self.is_visible(L.card_promo % name, timeout)

    def get_promo_quota(self, name: str) -> str:
        quota = self.get_text(L.label_promo_quota % name)
        self.step(f"iOS: Read Promo Quota: {name}")
        return quota

    def open_first_promo(self):
        self.tap(L.card_promo_first)
        self.step("iOS: Open First Promo")

    def open_promo_by_index(self, index: int):
        self.tap(L.card_promo_by_index % index)
        self.step(f"iOS: Open Promo #{index}")
