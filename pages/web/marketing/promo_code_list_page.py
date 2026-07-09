from pages.web.base_page import BasePage
from locators.web.marketing.promo_code_list_locators import PromoCodeListLocators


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

    def click_action_dropdown_code(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_dropdown_code % code)
        self.step(f"Click Action Dropdown for Code: {code}")

    def click_action_modify_code(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_modify_code % code)
        self.step(f"Click Modify Promo Code: {code}")

    def click_action_duplicate_code(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_duplicate_code % code)
        self.step(f"Click Duplicate Promo Code: {code}")

    def click_action_delete_code(self, code: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_delete_code % code)
        self.step(f"Click Delete Promo Code: {code}")
        
    def click_action_dropdown_name(self, name: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_dropdown_name % name)
        self.step(f"Click Action Dropdown for Code: {name}")

    def click_action_modify_name(self, name: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_modify_name % name)
        self.step(f"Click Modify Promo Code: {name}")

    def click_action_duplicate_name(self, name: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_duplicate_name % name)
        self.step(f"Click Duplicate Promo Code: {name}")

    def click_action_delete_name(self, name: str):
        self.click(PromoCodeListLocators.promo_list_tbl_action_delete_name % name)
        self.step(f"Click Delete Promo Code: {name}")

    # ── Table — row count ──────────────────────────────────────────────────────

    def count_rows(self) -> int:
        self.delay(3)
        rows = self.count(PromoCodeListLocators.promo_list_tbl_all_rows)
        self.step(f"Count Promo Rows: {rows}")
        return rows

    def verify_after_duplicate_promo(self, is_keep, total_row):
        expected = int(total_row) + 1 if is_keep == "1" else int(total_row)
        actual   = self.count_rows()
        print(f"{is_keep} type {type(is_keep)}")
        print(expected)
        if actual == expected:
            self.step(f"Verify Rows After Duplicate: {actual} == {expected} (PASS)")
        else:
            self.step(f"Verify Rows After Duplicate: expected {expected}, got {actual} (FAIL)", status="FAIL")
            raise AssertionError(
                f"Row count mismatch after duplicate: expected {expected}, got {actual}"
            )

    # ── Delete promo modal ─────────────────────────────────────────────────────

    def verify_delete_modal(self):
        self.expect_visible(PromoCodeListLocators.delete_promo_modal_title)
        self.step("Verify Delete Promo Modal")

    def confirm_delete_promo(self):
        self.click(PromoCodeListLocators.delete_promo_modal_confirm_btn)
        self.step("Confirm Delete Promo Code")

    def click_delete_go_back(self):
        self.click(PromoCodeListLocators.delete_promo_modal_go_back_btn)
        self.step("Click Go Back on Delete Modal")

    # ── Bulk create / duplicate modal ──────────────────────────────────────────

    def verify_bulk_duplicate_modal(self):
        self.expect_visible(PromoCodeListLocators.bulk_duplicate_modal_title)
        self.step("Verify Bulk Duplicate Modal")

    def close_bulk_duplicate_modal(self):
        self.click(PromoCodeListLocators.bulk_duplicate_modal_close_btn)
        self.step("Close Bulk Duplicate Modal")

    def search_original_promo(self, keyword: str):
        self.fill(PromoCodeListLocators.bulk_duplicate_original_promo_search_input, keyword)
        self.press_enter()
        self.step(f"Search Original Promo: {keyword}")

    def get_original_promo_selected(self) -> str:
        value = self.get_text(PromoCodeListLocators.bulk_duplicate_original_promo_selected_value)
        self.step(f"Read Selected Original Promo: {value}")
        return value

    def fill_bulk_notes(self, text: str):
        self.fill(PromoCodeListLocators.bulk_duplicate_notes_textarea, text)
        self.step("Fill Bulk Duplicate Notes")

    def fill_bulk_starting_number(self, number: str):
        self.fill(PromoCodeListLocators.bulk_duplicate_starting_number_input, str(number))
        self.step(f"Fill Starting Number: {number}")

    def fill_bulk_ending_number(self, number: str):
        self.fill(PromoCodeListLocators.bulk_duplicate_ending_number_input, str(number))
        self.step(f"Fill Ending Number: {number}")

    def select_suffix_random(self):
        self.click(PromoCodeListLocators.bulk_duplicate_suffix_random_radio)
        self.step("Select Suffix: Random")

    def select_suffix_predetermined(self):
        self.click(PromoCodeListLocators.bulk_duplicate_suffix_predetermined_radio)
        self.step("Select Suffix: Predetermined")
    

    def fill_suffix_length(self, length: str):
        self.fill(PromoCodeListLocators.bulk_duplicate_suffix_length_input, str(length))
        self.step(f"Fill Suffix Character Length: {length}")
    
    def fill_suffix(self, text: str):
        self.fill(PromoCodeListLocators.bulk_duplicate_suffix_input, text)
        self.step(f"Fill Suffix : {text}")

    def toggle_keep_original(self):
        self.click(PromoCodeListLocators.bulk_duplicate_keep_original_checkbox)
        self.step("Toggle Keep Original Promo in Batch")

    def verify_bulk_preview(self):
        self.expect_visible(PromoCodeListLocators.bulk_duplicate_preview_label)
        self.step("Verify Bulk Duplicate Preview")

    def click_bulk_cancel(self):
        self.click(PromoCodeListLocators.bulk_duplicate_cancel_btn)
        self.step("Click Cancel on Bulk Duplicate")

    def click_bulk_confirm_duplicate(self):
        self.click(PromoCodeListLocators.bulk_duplicate_confirm_btn)
        self.step("Click Duplicate Promo (Confirm)")

    # ── Bulk duplicate history modal ───────────────────────────────────────────

    def verify_bulk_history_modal(self):
        self.expect_visible(PromoCodeListLocators.bulk_history_modal_title)
        self.step("Verify Bulk Duplicate History Modal")

    def close_bulk_history_modal(self):
        self.click(PromoCodeListLocators.bulk_history_modal_close_btn)
        self.step("Close Bulk Duplicate History Modal")

    def verify_bulk_history_card(self, code: str):
        self.expect_visible(PromoCodeListLocators.bulk_history_card_by_code % code)
        self.step(f"Verify Bulk History Card: {code}")

    def get_bulk_history_status(self, code: str) -> str:
        status = self.get_text(PromoCodeListLocators.bulk_history_promo_code_status % code)
        self.step(f"Read Bulk History Status for {code}: {status}")
        return status

    def click_bulk_history_export(self, code: str):
        self.click(PromoCodeListLocators.bulk_history_export_by_xlsx % code)
        self.step(f"Export Bulk History XLSX: {code}")

    # ── Inject promos modal ────────────────────────────────────────────────────

    def verify_inject_modal(self):
        self.expect_visible(PromoCodeListLocators.inject_promo_modal_title)
        self.step("Verify Inject Promos Modal")

    def close_inject_modal(self):
        self.click(PromoCodeListLocators.inject_promo_modal_close_btn)
        self.step("Close Inject Promos Modal")

    def click_inject_single_tab(self):
        self.click(PromoCodeListLocators.inject_promo_single_tab)
        self.step("Click Single Inject Tab")

    def click_inject_bulk_excel_tab(self):
        self.click(PromoCodeListLocators.inject_promo_bulk_excel_tab)
        self.step("Click Bulk Inject (Excel) Tab")

    def search_inject_promo(self, keyword: str):
        self.fill(PromoCodeListLocators.inject_promo_select_search_input, keyword)
        self.step(f"Search Promo to Inject: {keyword}")

    def click_inject_user_select(self):
        self.click(PromoCodeListLocators.inject_promo_user_select_btn)
        self.step("Click Select User to Inject")

    def click_inject_cancel(self):
        self.click(PromoCodeListLocators.inject_promo_cancel_btn)
        self.step("Click Cancel on Inject Promo")

    def click_inject_confirm(self):
        self.click(PromoCodeListLocators.inject_promo_confirm_btn)
        self.step("Click Inject Promo (Confirm)")

    def click_download_inject_template(self):
        self.click(PromoCodeListLocators.inject_promo_download_template_btn)
        self.step("Click Download Inject Template")

    def upload_inject_file(self, file_path: str):
        self.upload_file(PromoCodeListLocators.inject_promo_upload_file_input, file_path)
        self.step(f"Upload Inject Excel File: {file_path}")

    def click_change_inject_file(self):
        self.click(PromoCodeListLocators.inject_promo_change_file_btn)
        self.step("Click Change File")

    def click_remove_inject_file(self):
        self.click(PromoCodeListLocators.inject_promo_remove_file_btn)
        self.step("Click Remove File")

    # ── Injected history modal ─────────────────────────────────────────────────

    def verify_injected_history_modal(self):
        self.expect_visible(PromoCodeListLocators.injected_history_modal_title)
        self.step("Verify Injected History Modal")

    def close_injected_history_modal(self):
        self.click(PromoCodeListLocators.injected_history_modal_close_btn)
        self.step("Close Injected History Modal")
    
    
    def verify_no_promo_codes_found(self):
        self.expect_visible(PromoCodeListLocators.empty_state_heading)
        self.expect_visible(PromoCodeListLocators.empty_state_message)
        self.step("Promo Not Found!")
