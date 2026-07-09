import os
from datetime import datetime

from config import REPORT_DIR, SCREENSHOTS_DIR, GENERATE_PDF
from helpers.pdf_report_helper import PDFReportHelper


class BaseFlow:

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

    # ── Internal ────────────────────────────────────────────────────────────────

    @staticmethod
    def _clear_screenshots():
        if os.path.exists(SCREENSHOTS_DIR):
            for f in os.listdir(SCREENSHOTS_DIR):
                if f.endswith(".png"):
                    os.remove(os.path.join(SCREENSHOTS_DIR, f))
