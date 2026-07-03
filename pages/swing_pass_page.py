import time

from SWING_ADMIN_PANEL.pages.base_page import BasePage
from SWING_ADMIN_PANEL.locators.swing_pass_locators import SwingPassLocators


class SwingPassPage(BasePage):

    # ── Sub-menu navigation ────────────────────────────────────────────────────

    def click_plan_settings(self):
        self.click(SwingPassLocators.menu_plan_settings)
        self.step("Click Plan Settings Sub-Menu")

    def click_subscribed_members(self):
        self.click(SwingPassLocators.menu_subscribe_member)
        self.step("Click Subscribed Members Sub-Menu")

    def verify_plan_settings_loaded(self):
        self.expect_visible(SwingPassLocators.menu_plan_settings)
        self.step("Verify Plan Settings Page Loaded")

    # ── Bulk Inject tab ────────────────────────────────────────────────────────

    def click_bulk_inject_tab(self):
        self.click(SwingPassLocators.tab_bulk_inject)
        self.step("Click Bulk Inject Tab")

    # ── Row management ─────────────────────────────────────────────────────────

    def click_add_row(self):
        self.click(SwingPassLocators.button_add_row)
        self.step("Click Add Row")

    def click_clear_all(self):
        self.click_and_accept_dialog(SwingPassLocators.button_clear_row)
        self.step("Click Clear All - Confirm Dialog")

    def set_qty_rows(self, qty: int):
        self.fill(SwingPassLocators.input_qty_row, str(qty))
        self.click(SwingPassLocators.button_add_qty_row)
        self.step(f"Set Qty Rows: {qty}")

    # ── Fill row data (row_index is 1-based) ───────────────────────────────────

    def fill_player_name(self, row_index: int, value: str):
        self.fill(SwingPassLocators.input_player_name % row_index, value)
        self.scroll_down(20)
        self.click(SwingPassLocators.div_player_name)
        # self.step(f"Row {row_index} - Fill Player Name: {value}")

    def fill_duration(self, row_index: int, value: str):
        self.fill(SwingPassLocators.input_durations % row_index, value)
        # self.step(f"Row {row_index} - Fill Duration: {value}")

    def fill_full_name(self, row_index: int, value: str):
        self.fill(SwingPassLocators.input_full_name % row_index, value)
        # self.step(f"Row {row_index} - Fill Full Name: {value}")

    def fill_photo(self, row_index: int, file_path: str):
        self.upload_file(SwingPassLocators.input_photo % row_index, file_path)
        # self.step(f"Row {row_index} - Upload Photo")

    def fill_notes(self, row_index: int, value: str):
        self.fill(SwingPassLocators.input_notes % row_index, value)
        # self.step(f"Row {row_index} - Fill Notes: {value}")

    def click_delete_row(self, row_index: int):
        self.click(SwingPassLocators.button_delete_row % row_index)
        self.step(f"Row {row_index} - Click Delete Row")
    
    def click_submit_bulk_inject(self):
        self.click_and_accept_dialog(SwingPassLocators.button_submit_bullk_inject)
        self.step(f"Click Submit Bulk Inject")
    
    def verify_toaster_row_player_active_subscription(self, row_index: int, player_name: str) -> bool:
        if self.is_visible(SwingPassLocators.error_message_active_subscription % row_index):
            self.step(f"Player Have Active Members {player_name}")
            self.click_delete_row(row_index)
            return True
        else:
            return False

    # ── Batch Result ───────────────────────────────────────────────────────────

    def wait_batch_result(self, timeout: int = 120_000) -> float:
        """Wait for Batch Result to appear. Returns elapsed seconds."""
        start = time.time()
        self.wait_visible(SwingPassLocators.title_batch_result, timeout)
        elapsed = round(time.time() - start, 2)
        self.step(f"Batch Result Appeared - Took {elapsed}s")
        return elapsed

    def get_total_count(self) -> str:
        value = self.get_text(SwingPassLocators.total_bulk_inject)
        self.step(f"Batch Result - Total: {value}")
        return value

    def get_succeeded_count(self) -> str:
        value = self.get_text(SwingPassLocators.total_succeed_inject)
        self.step(f"Batch Result - Succeeded: {value}")
        return value

    def get_failed_count(self) -> str:
        value = self.get_text(SwingPassLocators.total_failed_inject)
        self.step(f"Batch Result - Failed: {value}")
        return value

    def click_tab_all(self):
        self.click(SwingPassLocators.tab_table_all)
        self.step("Click Tab - All")

    def click_tab_success(self):
        self.click(SwingPassLocators.tab_table_success)
        self.step("Click Tab - Success")

    def click_tab_failed(self):
        self.click(SwingPassLocators.tab_table_failed)
        self.step("Click Tab - Failed")
            
            
