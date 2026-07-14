import os
import time
from datetime import datetime

from playwright.sync_api import Page, expect

from config import SCREENSHOTS_DIR

TIMEOUT        = 5_000   # action timeout (click / fill / wait)
VERIFY_TIMEOUT = 8_000   # assertion timeout (expect_visible / expect_text)


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # ── Click ──────────────────────────────────────────────────────────────────

    def click(self, selector: str, timeout: int = TIMEOUT):
        print(f"  [CLICK] {selector}")
        el = self.page.locator(selector).first
        el.wait_for(state="visible", timeout=timeout)
        el.focus()
        el.click()

    # ── Fill ───────────────────────────────────────────────────────────────────

    def fill(self, selector: str, text, timeout: int = TIMEOUT):
        # Excel cells come back as int/float/datetime; Playwright.fill needs a str.
        text = str(text)
        print(f"  [FILL ] {selector}  →  {text!r}")
        el = self.page.locator(selector).first
        el.wait_for(state="visible", timeout=timeout)
        el.scroll_into_view_if_needed()
        el.focus()
        el.fill(text)

    # ── Read ───────────────────────────────────────────────────────────────────

    def get_text(self, selector: str, timeout: int = TIMEOUT) -> str:
        self.page.locator(selector).first.wait_for(state="visible", timeout=timeout)
        return self.page.locator(selector).first.inner_text()

    # ── Count ──────────────────────────────────────────────────────────────────

    def count(self, selector: str) -> int:
        """Return how many elements match the locator (0 if none)."""
        n = self.page.locator(selector).count()
        print(f"  [COUNT] {selector}  →  {n}")
        return n

    # ── Wait ───────────────────────────────────────────────────────────────────

    def wait_visible(self, selector: str, timeout: int = TIMEOUT):
        self.page.locator(selector).first.wait_for(state="visible", timeout=timeout)

    def wait_gone(self, selector: str, timeout: int = TIMEOUT):
        self.page.locator(selector).first.wait_for(state="hidden", timeout=timeout)

    def sleep(self, seconds: float):
        time.sleep(seconds)

    # ── Presence checks ────────────────────────────────────────────────────────

    def is_visible(self, selector: str, timeout: int = 5_00) -> bool:
        try:
            self.page.locator(selector).first.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    # ── Assert ─────────────────────────────────────────────────────────────────

    def expect_visible(self, selector: str, timeout: int = VERIFY_TIMEOUT):
        print(f"  [VERIFY VISIBLE ] {selector}")
        expect(self.page.locator(selector).first).to_be_visible(timeout=timeout)

    def expect_text(self, selector: str, expected: str, timeout: int = VERIFY_TIMEOUT):
        print(f"  [VERIFY TEXT    ] {selector}  ==  {expected!r}")
        expect(self.page.locator(selector).first).to_have_text(expected, timeout=timeout)

    def expect_text_contains(self, selector: str, partial: str, timeout: int = VERIFY_TIMEOUT):
        print(f"  [VERIFY CONTAINS] {selector}  ⊃  {partial!r}")
        expect(self.page.locator(selector).first).to_contain_text(partial, timeout=timeout)

    # ── Keyboard ───────────────────────────────────────────────────────────────

    def press_key(self, selector: str, key: str, timeout: int = TIMEOUT):
        el = self.page.locator(selector).first
        el.wait_for(state="visible", timeout=timeout)
        el.press(key)

    def press_arrow_down(self, selector: str = None, timeout: int = TIMEOUT):
        if selector:
            self.press_key(selector, "ArrowDown", timeout)
        else:
            self.page.keyboard.press("ArrowDown")

    def press_arrow_up(self, selector: str = None, timeout: int = TIMEOUT):
        if selector:
            self.press_key(selector, "ArrowUp", timeout)
        else:
            self.page.keyboard.press("ArrowUp")

    def press_enter(self, selector: str = None, timeout: int = TIMEOUT):
        if selector:
            self.press_key(selector, "Enter", timeout)
        else:
            self.page.keyboard.press("Enter")

    def press_escape(self, selector: str = None, timeout: int = TIMEOUT):
        if selector:
            self.press_key(selector, "Escape", timeout)
        else:
            self.page.keyboard.press("Escape")

    def press_tab(self, selector: str = None, timeout: int = TIMEOUT):
        if selector:
            self.press_key(selector, "Tab", timeout)
        else:
            self.page.keyboard.press("Tab")

    # ── Scroll ─────────────────────────────────────────────────────────────────

    def scroll_down(self, amount: int = 300):
        self.page.mouse.wheel(0, amount)

    def scroll_up(self, amount: int = 300):
        self.page.mouse.wheel(0, -amount)

    # ── Dialog handling ────────────────────────────────────────────────────────

    def click_and_accept_dialog(self, selector: str, timeout: int = TIMEOUT):
        """Click an element that triggers a JS confirm/alert and auto-accept it."""
        self.page.once("dialog", lambda dialog: dialog.accept())
        el = self.page.locator(selector).first
        el.wait_for(state="visible", timeout=timeout)
        el.scroll_into_view_if_needed()
        el.click()

    def click_and_dismiss_dialog(self, selector: str, timeout: int = TIMEOUT):
        """Click an element that triggers a JS confirm and auto-dismiss (Cancel) it."""
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        el = self.page.locator(selector).first
        el.wait_for(state="visible", timeout=timeout)
        el.scroll_into_view_if_needed()
        el.click()

    # ── File upload ────────────────────────────────────────────────────────────

    def upload_file(self, selector: str, file_path: str, timeout: int = TIMEOUT):
        # wait for the input to exist in DOM (it is hidden, so don't check visible)
        self.page.locator(selector).first.wait_for(state="attached", timeout=timeout)
        self.page.locator(selector).first.set_input_files(file_path)

    # ── Screenshot ─────────────────────────────────────────────────────────────

    def screenshot(self, name: str) -> str:
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        ts   = time.strftime("%Y%m%d_%H%M%S")
        safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)
        path = os.path.join(SCREENSHOTS_DIR, f"{safe}_{ts}.png")
        self.page.screenshot(path=path)
        return path

    # ── Step ───────────────────────────────────────────────────────────────────

    def step(self, name: str, status: str = "PASS") -> str:
        print(f"  [STEP  ] {name}")
        from helpers.pdf_report_helper import PDFReportHelper
        path = self.screenshot(name)
        PDFReportHelper.get_instance().add_step(name, path, status)
        return path
    
    def delay(self, time_delay = 3):
        time.sleep(time_delay)
        
    
    
    def _to_iso_date(self, value) -> str:
        if isinstance(value, datetime):
            return value.strftime("%Y-%m-%d")
        s = str(value).strip()
        for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y", "%m/%d/%y",
                    "%Y-%m-%d %H:%M:%S", "%m/%d/%Y %H:%M:%S"):
            try:
                return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
            except ValueError:
                continue
        return s  # last resort: pass through and let Playwright surface it
