import os
from datetime import datetime

from config import REPORT_DIR, SCREENSHOTS_DIR, GENERATE_PDF, BUNDLE_ID
from helpers.pdf_report_helper import PDFReportHelper


class BaseFlow:
    """Base for native-iOS (Appium) flows.

    Holds the same PDF-report lifecycle as the web BaseFlow — the reporting
    logic is platform-agnostic (it only touches the PDF helper + screenshots
    folder), so iOS flows get identical report output without importing the web
    package. iOS-specific app helpers (restart/relaunch, etc.) can be added here
    later so every iOS flow inherits them.
    """

    # ── Init PDF ────────────────────────────────────────────────────────────────

    def init_pdf(self, tc_id: str = "", tc_name: str = "") -> PDFReportHelper:
        """Start a fresh PDF report and return the helper instance.

        Resets the singleton so the new report has no leftover sections/steps,
        optionally stamps it with the test-case id/name, and stashes it on the
        flow as ``self.pdf_report``.

        No-op when ``GENERATE_PDF`` is False, so the report stays empty and the
        pytest PDF lifecycle skips generation entirely.
        """
        if not GENERATE_PDF:
            self.pdf_report = None
            return None
        PDFReportHelper.reset()
        report = PDFReportHelper.get_instance()
        if tc_id or tc_name:
            report.set_metadata(tc_id, tc_name)
        self.pdf_report = report
        return report

    # ── Generate PDF ────────────────────────────────────────────────────────────

    def generate_pdf(
        self,
        status: str = "PASS",
        output_dir: str = REPORT_DIR,
        clear_screenshots: bool = True,
    ) -> str:
        # No-op when reporting is switched off in config.
        if not GENERATE_PDF:
            return ""

        report = getattr(self, "pdf_report", None) or PDFReportHelper.get_instance()

        os.makedirs(output_dir, exist_ok=True)

        tc_id   = report._tc_id
        tc_name = report._tc_name
        raw     = f"{tc_id} - {tc_name}" if (tc_id and tc_name) else (tc_id or tc_name or "report")
        safe    = "".join(c if c.isalnum() or c in "-_ " else "_" for c in raw).strip()
        ts      = datetime.now().strftime("%Y%m%d_%H%M%S")
        output  = os.path.join(output_dir, f"{safe}_{ts}.pdf")

        report.generate(output, overall_status=status)

        if clear_screenshots:
            self._clear_screenshots()

        # Reset so the autouse pytest lifecycle can't emit a duplicate PDF for
        # the same content (it regenerates whenever the report still has data).
        PDFReportHelper.reset()

        return output

    # ── App lifecycle (Appium) ────────────────────────────────────────────────────

    def _driver(self):
        """The Appium driver, found on any page this flow holds (every iOS page
        stores it as `.driver`)."""
        for value in vars(self).values():
            driver = getattr(value, "driver", None)
            if driver is not None:
                return driver
        raise RuntimeError(
            "No Appium driver found — this flow holds no page with a `.driver`."
        )

    def force_close_app(self, bundle_id: str = BUNDLE_ID):
        """Force-quit the native app (like swiping it away from the app switcher)."""
        self._driver().terminate_app(bundle_id)

    def launch_app(self, bundle_id: str = BUNDLE_ID):
        """Launch / bring the native app to the foreground."""
        self._driver().activate_app(bundle_id)

    def restart_app(self, bundle_id: str = BUNDLE_ID):
        """Force close then relaunch the native app."""
        driver = self._driver()
        driver.terminate_app(bundle_id)
        driver.activate_app(bundle_id)

    # ── Internal ────────────────────────────────────────────────────────────────

    @staticmethod
    def _clear_screenshots():
        if os.path.exists(SCREENSHOTS_DIR):
            for f in os.listdir(SCREENSHOTS_DIR):
                if f.endswith(".png"):
                    os.remove(os.path.join(SCREENSHOTS_DIR, f))
