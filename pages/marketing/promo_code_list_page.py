from SWING_ADMIN_PANEL.pages.base_page import BasePage
from SWING_ADMIN_PANEL.locators.marketing.promo_code_list_locators import PromoCodeListLocators


class PromoCodeListPage(BasePage):

    # ── Page load verification ─────────────────────────────────────────────────

    def wait_until_loaded(self, timeout: int = 15_000):
        self.wait_visible(PromoCodeListLocators.promo_list_page_title, timeout)
        self.step("Verify Promo Code List Page Loaded")

    def verify_page_title(self):
        self.expect_visible(PromoCodeListLocators.promo_list_page_title)
        self.step("Verify Page Title - Promo codes")

    def verify_page_subtitle(self):
        self.expect_visible(PromoCodeListLocators.promo_list_page_subtitle)
        self.step("Verify Page Subtitle Visible")

    # ── Search ─────────────────────────────────────────────────────────────────

    def search_promo_code(self, keyword: str):
        self.fill(PromoCodeListLocators.promo_list_search_input, keyword)
        self.step(f"Search Promo Code: {keyword}")

    # ── Create button ──────────────────────────────────────────────────────────

    def click_create_new_promo_code(self):
        self.click(PromoCodeListLocators.promo_list_create_btn)
        self.step("Click Create New Promo Code")

    # ── More actions dropdown ──────────────────────────────────────────────────

    def click_more_actions(self):
        self.click(PromoCodeListLocators.promo_list_more_actions_btn)
        self.step("Click More Actions Dropdown")

    def click_export_xlsx(self):
        self.click(PromoCodeListLocators.promo_list_export_xlsx_btn)
        self.step("Click Export Promo List as XLSX")

    def click_bulk_create(self):
        self.click(PromoCodeListLocators.promo_list_bulk_create_btn)
        self.step("Click Bulk Create / Duplicate Promo")

    def click_bulk_history(self):
        self.click(PromoCodeListLocators.promo_list_bulk_history_btn)
        self.step("Click See Bulk Duplicate History")

    def click_inject_promos(self):
        self.click(PromoCodeListLocators.promo_list_inject_promos_btn)
        self.step("Click Inject Promos into Users")

    def click_injected_history(self):
        self.click(PromoCodeListLocators.promo_list_injected_history_btn)
        self.step("Click See Injected History")

    # ── Table headers ──────────────────────────────────────────────────────────

    def verify_table_headers(self):
        self.expect_visible(PromoCodeListLocators.th_promo_list_number)
        self.expect_visible(PromoCodeListLocators.th_promo_list_title)
        self.expect_visible(PromoCodeListLocators.th_promo_list_code)
        self.expect_visible(PromoCodeListLocators.th_promo_list_amount)
        self.expect_visible(PromoCodeListLocators.th_promo_list_date_validity)
        self.expect_visible(PromoCodeListLocators.th_promo_list_promo_type)
        self.expect_visible(PromoCodeListLocators.th_promo_list_category)
        self.step("Verify Promo Code List Table Headers")

    # ── Table rows ─────────────────────────────────────────────────────────────

    def verify_row_by_code(self, code: str):
        self.expect_visible(PromoCodeListLocators.promo_list_tbl_row_by_code % code)
        self.step(f"Verify Row Exists for Promo Code: {code}")

    # ── Column assertions ──────────────────────────────────────────────────────

    def verify_col_amount(self, code: str, amount: str):
        self.expect_visible(PromoCodeListLocators.promo_list_tbl_col_amount % (code, amount))
        self.step(f"Verify Amount: {amount} for Code: {code}")

    def verify_col_date_validity(self, code: str, date_validity: str):
        self.expect_visible(PromoCodeListLocators.promo_list_tbl_col_date_validity % (code, date_validity))
        self.step(f"Verify Date Validity: {date_validity} for Code: {code}")

    def verify_col_promo_type(self, code: str, promo_type: str):
        self.expect_visible(PromoCodeListLocators.promo_list_tbl_col_promo_type % (code, promo_type))
        self.step(f"Verify Promo Type: {promo_type} for Code: {code}")

    def verify_col_category(self, code: str, category: str):
        self.expect_visible(PromoCodeListLocators.promo_list_tbl_col_category % (code, category))
        self.step(f"Verify Category: {category} for Code: {code}")

    # ── Row action dropdown ────────────────────────────────────────────────────

    def click_action_dropdown(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_dropdown % code)
        self.step(f"Click Action Dropdown for Code: {code}")

    def click_action_modify(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_modify % code)
        self.step(f"Click Modify Promo Code: {code}")

    def click_action_duplicate(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_duplicate % code)
        self.step(f"Click Duplicate Promo Code: {code}")

    def click_action_delete(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_delete % code)
        self.step(f"Click Delete Promo Code: {code}")
