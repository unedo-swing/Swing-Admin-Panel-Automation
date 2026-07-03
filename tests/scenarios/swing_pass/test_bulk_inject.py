import json
import os
from datetime import datetime

import pytest
from SWING_ADMIN_PANEL.helpers.excel_helper import ExcelHelper
from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper
from SWING_ADMIN_PANEL.config import EXCEL_FILE, BULK_INJECT_DATA, ADMIN_EMAIL, ADMIN_PASSWORD, ROOT
from SWING_ADMIN_PANEL.pages.login_page import LoginPage
from SWING_ADMIN_PANEL.pages.dashboard_page import DashboardPage
from SWING_ADMIN_PANEL.pages.sidemenu_page import SidemenuPage
from SWING_ADMIN_PANEL.pages.swing_pass_page import SwingPassPage

SHEET      = "SWING_PASS"
BATCH_SIZE_FIRST = 0  # change this to run more or fewer rows
BATCH_SIZE_LAST = 500

NETWORK_LOG_DIR = os.path.join(ROOT, "network_logs")


class TestBulkInject:

    # @pytest.mark.run_only
    def test_bulk_inject_swing_pass(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        dashboard: DashboardPage,
        sidemenu: SidemenuPage,
        swing_pass_page: SwingPassPage,
    ):
        # ── Test case metadata ─────────────────────────────────────────────────
        tc_excel = ExcelHelper(EXCEL_FILE)
        tc_row   = tc_excel.get_rows_by_action(SHEET, "run")[0]
        pdf_report.set_metadata(tc_row.get("TC_ID"), tc_row.get("TC_NAME"))

        # ── Bulk inject data ───────────────────────────────────────────────────
        bulk_excel = ExcelHelper(BULK_INJECT_DATA)
        bulk_sheet = bulk_excel.get_first_sheet_name()
        bulk_rows  = bulk_excel.get_all_rows(bulk_sheet)[BATCH_SIZE_FIRST:BATCH_SIZE_LAST]

        # ── Login & navigate ───────────────────────────────────────────────────
        login_page.wait_until_loaded()
        login_page.enter_email(ADMIN_EMAIL)
        login_page.enter_password(ADMIN_PASSWORD)
        login_page.click_login()

        dashboard.wait_until_loaded()
        dashboard.click_hamburger_menu()
        sidemenu.click_swing_pass()
        swing_pass_page.click_plan_settings()
        swing_pass_page.click_subscribed_members()
        swing_pass_page.click_bulk_inject_tab()
        swing_pass_page.click_clear_all()
        swing_pass_page.set_qty_rows(BATCH_SIZE_LAST - BATCH_SIZE_FIRST)

        # ── Fill rows ──────────────────────────────────────────────────────────
        #
        # form_row  = number of valid (non-deleted) rows currently in the form.
        # Each iteration adds one new row at the bottom via click_add_row().
        # If the row is rejected (active subscription), it is deleted from the
        # form and form_row stays the same — so the next player fills the same
        # bottom position after the next click_add_row().
        #
        form_row = 0

        for excel_idx, bulk_row in enumerate(bulk_rows):
            player_name = bulk_row.get("FIRST_PLAYER_NAME", "").strip() + " " +bulk_row.get("LAST_PLAYER_NAME", "").strip()
            if not player_name:
                continue

            # swing_pass_page.click_add_row()
            current_form_row = form_row + 1

            # fill player name (triggers autocomplete / validation)
            swing_pass_page.fill_player_name(current_form_row, player_name)

            # check for active subscription error on this row
            has_error = swing_pass_page.verify_toaster_row_player_active_subscription(
                current_form_row, player_name
            )

            if has_error:
                # write FAILED result back to the source Excel
                bulk_excel.write_row_result(bulk_sheet, excel_idx, {
                    "STATUS":  "FAILED",
                    "MESSAGE": "Player already has an active subscription",
                })
                # form_row is unchanged — the deleted row slot is gone and
                # the next click_add_row() will append at form_row + 1 again
            else:
                swing_pass_page.fill_duration(current_form_row, bulk_row.get("DURATION", ""))
                # swing_pass_page.fill_full_name(current_form_row, bulk_row.get("FULL_NAME", ""))

                photo = bulk_row.get("PATH_PHOTO", "").strip()
                if photo:
                    swing_pass_page.fill_photo(current_form_row, photo)

                swing_pass_page.fill_notes(current_form_row, bulk_row.get("NOTES", ""))
                form_row += 1

        # ── Attach POST listeners right before submit ──────────────────────────
        _post_requests:  list[dict] = []
        _post_responses: dict[str, dict] = {}

        def _on_request(request):
            if request.method == "POST":
                _post_requests.append({
                    "url":     request.url,
                    "headers": dict(request.headers),
                    "body":    request.post_data or "",
                })

        def _on_response(response):
            if response.request.method == "POST":
                try:
                    body = response.json()
                except Exception:
                    try:
                        body = response.text()
                    except Exception:
                        body = "[unreadable]"
                _post_responses[response.url] = {
                    "status": response.status,
                    "body":   body,
                }

        raw_page = swing_pass_page.page
        raw_page.on("request",  _on_request)
        raw_page.on("response", _on_response)

        # ── Submit — block until the POST response arrives ─────────────────────
        # expect_response waits for the first POST response before returning.
        # This guarantees _on_request and _on_response have both fired before
        # we save, so the file is written even if wait_batch_result() later fails.
        with raw_page.expect_response(
            lambda r: r.request.method == "POST",
            timeout=30_000,
        ):
            swing_pass_page.click_submit_bulk_inject()

        raw_page.remove_listener("request",  _on_request)
        raw_page.remove_listener("response", _on_response)

        # ── Save captured POST calls immediately ───────────────────────────────
        combined = []
        for req in _post_requests:
            entry = {
                "url":             req["url"],
                "request_headers": req["headers"],
                "request_body":    req["body"],
            }
            resp = _post_responses.get(req["url"])
            if resp:
                entry["response_status"] = resp["status"]
                entry["response_body"]   = resp["body"]
            combined.append(entry)

        os.makedirs(NETWORK_LOG_DIR, exist_ok=True)
        ts       = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = os.path.join(NETWORK_LOG_DIR, f"post_requests_{ts}.json")
        with open(log_file, "w", encoding="utf-8") as f:
            json.dump(combined, f, indent=2, ensure_ascii=False)

        swing_pass_page.step(
            f"POST captured ({len(combined)}) → network_logs/post_requests_{ts}.json"
        )

        # ── Batch result ───────────────────────────────────────────────────────
        elapsed   = swing_pass_page.wait_batch_result()
        total     = swing_pass_page.get_total_count()
        succeeded = swing_pass_page.get_succeeded_count()
        failed    = swing_pass_page.get_failed_count()

        pdf_report.start_section(
            f"Batch Result — Total: {total} | Succeeded: {succeeded} "
            f"| Failed: {failed} | Time: {elapsed}s"
        )

        swing_pass_page.click_tab_all()
