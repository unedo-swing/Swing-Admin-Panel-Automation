from pages.web.base_page import BasePage
from locators.web.marketing.featured_promos_locators import FeaturedPromosLocators


class FeaturedPromosPage(BasePage):
    

    # ── Category tabs ──────────────────────────────────────────────────────────
    # Map a tab label to its locator so a single method can drive every tab.
    _TAB_LOCATORS = {
        "Driving Range": FeaturedPromosLocators.featured_promos_tab_driving_range,
        "Tee Time":                  FeaturedPromosLocators.featured_promos_tab_golf_course,
        "Tournament":                   FeaturedPromosLocators.featured_promos_tab_tournament,
        "Marketplace":                  FeaturedPromosLocators.featured_promos_tab_marketplace,
    }
    
    def wait_until_loaded(self, tab_name,timeout: int = 15_000):
        self.wait_visible(self._TAB_LOCATORS[tab_name])
        self.step("Verify Promo Code List Page Loaded")

    def click_tab(self, tab_name: str):
        self.click(self._TAB_LOCATORS[tab_name])
        self.step(f"Click Tab: {tab_name}")

    def click_tab_driving_range(self):
        self.click(FeaturedPromosLocators.featured_promos_tab_driving_range)
        self.step("Click Tab: Driving range & virtual golf")

    def click_tab_golf_course(self):
        self.click(FeaturedPromosLocators.featured_promos_tab_golf_course)
        self.step("Click Tab: Golf course")

    def click_tab_tournament(self):
        self.click(FeaturedPromosLocators.featured_promos_tab_tournament)
        self.step("Click Tab: Tournament")

    def click_tab_marketplace(self):
        self.click(FeaturedPromosLocators.featured_promos_tab_marketplace)
        self.step("Click Tab: Marketplace")

    def verify_tab_visible(self, tab_name: str):
        self.expect_visible(self._TAB_LOCATORS[tab_name])
        self.step(f"Verify Tab Visible: {tab_name}")

    # ── Add a promo ────────────────────────────────────────────────────────────

    def click_add_promo(self):
        self.click(FeaturedPromosLocators.featured_promos_add_btn)
        self.step("Click Add a Promo")

    def open_promo_select(self):
        self.click(FeaturedPromosLocators.promo_select_control)
        self.step("Open Promo Select Dropdown")

    def search_promo_in_select(self, keyword: str):
        self.fill(FeaturedPromosLocators.promo_select_search_input, keyword)
        self.press_enter()
        self.step(f"Search Promo in Select: {keyword}")

    def cancel_promo_select(self):
        self.click(FeaturedPromosLocators.promo_select_cancel_btn)
        self.step("Cancel Promo Select")

    # ── Find / search promos on the page ───────────────────────────────────────

    def find_promo_code(self, keyword: str):
        self.fill(FeaturedPromosLocators.featured_promos_find_promos_code_input, keyword)
        self.press_enter
        self.step(f"Find Promo Codes: {keyword}")

    # ── Course / tournament cells ──────────────────────────────────────────────

    def click_golf_course_cell(self, name: str):
        self.click(FeaturedPromosLocators.featured_promos_golf_course_td % name)
        self.step(f"Click Golf Course Cell: {name}")

    def click_tournament_cell(self, name: str):
        self.click(FeaturedPromosLocators.featured_promos_tournament_td % name)
        self.step(f"Click Tournament Cell: {name}")

    def verify_course_title(self, name: str):
        self.expect_visible(FeaturedPromosLocators.featured_promos_course_title_text % name)
        self.step(f"Verify Course Title: {name}")

    # ── Promo rows ─────────────────────────────────────────────────────────────

    def verify_row_by_name(self, name: str):
        self.expect_visible(FeaturedPromosLocators.featured_promos_row_title_by_name % name)
        self.step(f"Verify Promo Row Visible: {name}")

    def get_row_expiry(self, name: str) -> str:
        expiry = self.get_text(FeaturedPromosLocators.featured_promos_row_expiry_by_name % name)
        self.step(f"Read Promo Expiry for: {name}")
        return expiry

    def click_delete_promo(self, name: str):
        self.click(FeaturedPromosLocators.featured_promos_delete_btn_by_name % name)
        self.step(f"Click Delete Promo: {name}")

    def verify_row_removed(self, name: str):
        self.wait_gone(FeaturedPromosLocators.featured_promos_row_by_name % name)
        self.step(f"Verify Promo Row Removed: {name}")

    # ── Reorder (drag & drop) ──────────────────────────────────────────────────

    def drag_promo_above(self, name: str, target_name: str):
        """Drag the promo `name` (by its drag handle) onto the `target_name` row."""
        handle = self.page.locator(
            FeaturedPromosLocators.featured_promos_drag_handle_by_name % name
        ).first
        target = self.page.locator(
            FeaturedPromosLocators.featured_promos_row_by_name % target_name
        ).first
        handle.scroll_into_view_if_needed()
        handle.drag_to(target)
        self.step(f"Drag Promo '{name}' onto '{target_name}'")

    # ── Close ──────────────────────────────────────────────────────────────────

    def click_close(self):
        self.click(FeaturedPromosLocators.featured_promos_close_btn)
        self.step("Click Close")
