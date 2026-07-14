import io
import re
from datetime import datetime, timedelta

from PIL import Image
from appium.webdriver.common.appiumby import AppiumBy

from pages.ios.base_page import BasePage
from locators.ios.tee_time.golf_course_details_locators import GolfCourseDetailsLocators as L


class GolfCourseDetailsPage(BasePage):
    """Native app — Golf course details / tee-time booking screen.

    Several locators are parameterised by the venue name (`%s`), so pass the
    course name when a method needs it.
    """

    # ── Header ───────────────────────────────────────────────────────────────────

    def wait_until_loaded(self):
        self.wait_visible(L.title_golf_course_details)
        self.step("iOS: Golf Course Details Loaded")

    def go_back(self):
        self.tap(L.btn_back)
        self.step("iOS: Back from Golf Course Details")

    def share(self):
        self.tap(L.btn_share)
        self.step("iOS: Share Golf Course")

    # ── Venue info ───────────────────────────────────────────────────────────────

    def verify_venue_name(self, name: str):
        self.expect_visible(L.label_venue_name % name)
        self.step(f"iOS: Verify Venue Name: {name}")

    def get_venue_distance(self) -> str:
        text = self.get_text(L.label_venue_distance)
        self.step("iOS: Read Venue Distance")
        return text

    # ── Promo section ────────────────────────────────────────────────────────────

    def verify_promo_visible(self, promo_text: str):
        self.scroll_to(L.card_promo % promo_text)
        self.expect_visible(L.card_promo % promo_text)
        self.step(f"iOS: Verify Course Promo Visible: {promo_text}")

    def open_first_promo(self):
        self.tap(L.card_promo_first)
        self.step("iOS: Open First Course Promo")

    def see_all_promos(self):
        self.tap(L.btn_see_all_promo)
        self.step("iOS: See All Promos")

    # ── Date picker (inline week strip) ──────────────────────────────────────────

    def open_calendar(self, golf_course: str):
        self.tap(L.button_open_calender % golf_course)
        self.step("iOS: Open Calendar")

    def prev_week(self, month_label: str):
        self.tap(L.button_arrow_left_calender % month_label)
        self.step("iOS: Previous Week")

    def next_week(self, month_label: str):
        self.tap(L.button_arrow_right_calender % month_label)
        self.step("iOS: Next Week")

    def select_date(self, date_label: str):
        self.tap(L.btn_date % date_label)
        self.step(f"iOS: Select Date: {date_label}")

    def select_calendar_date(self, date_label: str):
        self.tap(L.button_date_calender % date_label)
        self.step(f"iOS: Select Calendar Date: {date_label}")

    def verify_date_enabled(self, date_label: str):
        self.expect_present(L.btn_date_enabled % date_label)
        self.step(f"iOS: Verify Date Enabled: {date_label}")

    def verify_date_disabled(self, date_label: str):
        self.expect_present(L.btn_date_disabled % date_label)
        self.step(f"iOS: Verify Date Disabled: {date_label}")

    def verify_maintenance_notice(self, notice_text: str):
        self.is_present(L.label_maintenance_notice % notice_text)
        self.scroll_to(L.label_maintenance_notice % notice_text)
        self.expect_visible(L.label_maintenance_notice % notice_text)
        self.step(f"iOS: Verify Maintenance Notice: {notice_text}")

    # ── Session tabs ─────────────────────────────────────────────────────────────

    def select_day_session(self):
        self.tap(L.tab_day_session)
        self.step("iOS: Select Day Session")

    def select_night_session(self):
        self.tap(L.tab_night_session)
        self.step("iOS: Select Night Session")

    # ── Tee-time slots ───────────────────────────────────────────────────────────

    def select_first_tee_time(self):
        self.tap(L.slot_tee_time_first)
        self.step("iOS: Select First Tee Time")

    def select_tee_time(self, slot_text: str):
        self.tap(self._slot_locator(slot_text))
        self.step(f"iOS: Select Tee Time: {slot_text}")

    def select_tee_time_by_index(self, index: int):
        self.tap(L.slot_tee_time_by_index % index)
        self.step(f"iOS: Select Tee Time #{index}")

    # ── Slot availability (brightness of the slot TEXT) ───────────────────────────
    # A disabled tee-time slot renders as light-gray text; an enabled one as
    # near-black text. Sample the darkest ~5% of the slot cell (the glyphs) — far
    # more reliable than a single pixel that usually lands on white background.
    # A tee-time slot label is a RANGE, e.g. "06:00 - 06:30".
    SLOT_THRESHOLD = 120

    @staticmethod
    def slot_label(start: str, interval_min: int = 30) -> str:
        t = datetime.strptime(str(start), "%H:%M")
        end = t + timedelta(minutes=interval_min)
        return f"{t.strftime('%H:%M')} - {end.strftime('%H:%M')}"

    @staticmethod
    def _slot_locator(slot_text: str) -> str:
        """Dash/space-agnostic locator for a tee-time slot. The app renders the
        separator as either a short hyphen '-' or a long dash '–'/'—', so match
        on the two time values instead. Also tolerates '17.30'-style typos.
        Falls back to a plain contains() when two times can't be parsed."""
        times = re.findall(r"\d{1,2}[:.]\d{2}", str(slot_text))
        if len(times) >= 2:
            a, b = times[0].replace(".", ":"), times[1].replace(".", ":")
            return (f"//XCUIElementTypeStaticText[contains(@name,'{a}') "
                    f"and contains(@name,'{b}')]")
        return L.slot_tee_time % slot_text

    def _slot_brightness(self, slot_text: str) -> float:
        """Mean brightness (0–255) of the darkest ~5% of the slot cell (its text).
        Low ⇒ dark text (enabled); high ⇒ gray text (disabled). `slot_text` is
        the range label, e.g. '06:00 - 06:30' (any dash)."""
        locator = self._slot_locator(slot_text)
        self.scroll_to(locator)
        el = self.driver.find_element(AppiumBy.XPATH, locator)
        img = Image.open(io.BytesIO(el.screenshot_as_png)).convert("L")
        pixels = sorted(img.getdata())
        darkest = pixels[: max(1, len(pixels) // 20)]
        return sum(darkest) / len(darkest)

    def is_slot_disabled(self, slot_text: str, threshold: float = None) -> bool:
        threshold = self.SLOT_THRESHOLD if threshold is None else threshold
        return self._slot_brightness(slot_text) > threshold

    def verify_slot_disabled(self, slot_text: str, threshold: float = None):
        threshold = self.SLOT_THRESHOLD if threshold is None else threshold
        brightness = self._slot_brightness(slot_text)
        assert brightness > threshold, (
            f"Expected tee-time slot '{slot_text}' to be DISABLED/gray (text "
            f"brightness > {threshold}) but measured {brightness:.1f}"
        )
        self.step(f"iOS: Verify Slot Disabled: {slot_text}")

    def verify_slot_enabled(self, slot_text: str, threshold: float = None):
        threshold = self.SLOT_THRESHOLD if threshold is None else threshold
        brightness = self._slot_brightness(slot_text)
        assert brightness <= threshold, (
            f"Expected tee-time slot '{slot_text}' to be ENABLED/dark (text "
            f"brightness <= {threshold}) but measured {brightness:.1f}"
        )
        self.step(f"iOS: Verify Slot Enabled: {slot_text}")

    def verify_disabled_range(self, start_time: str, end_time: str,
                              interval_min: int = 30):
        t    = datetime.strptime(str(start_time), "%H:%M")
        stop = datetime.strptime(str(end_time), "%H:%M")
        while t < stop:
            self.verify_slot_disabled(self.slot_label(t.strftime("%H:%M"), interval_min))
            t += timedelta(minutes=interval_min)

    @staticmethod
    def _split_slots(slot_csv) -> list:
        """Split a TIME_SLOT_DAY / TIME_SLOT_NIGHT cell into slot labels.
        e.g. '06:30 - 07:00, 07:00 - 07:30' → ['06:30 - 07:00', '07:00 - 07:30']."""
        return [s.strip() for s in str(slot_csv).split(",") if s.strip()]

    def verify_slots_disabled(self, slot_csv):
        """Verify every slot listed in `slot_csv` is disabled/grayed. Pass the
        session's data column, e.g. data['TIME_SLOT_DAY']."""
        for label in self._split_slots(slot_csv):
            self.verify_slot_disabled(label)

    def verify_slots_enabled(self, slot_csv):
        """Verify every slot listed in `slot_csv` is enabled/dark."""
        for label in self._split_slots(slot_csv):
            self.verify_slot_enabled(label)

    # ── Calendar date labels ──────────────────────────────────────────────────────

    @staticmethod
    def _parse_date(value) -> datetime:
        if isinstance(value, datetime):
            return value
        s = str(value).strip()
        for fmt in ("%d/%m/%Y", "%d/%m/%y", "%Y-%m-%d", "%m/%d/%Y"):
            try:
                return datetime.strptime(s, fmt)
            except ValueError:
                continue
        raise ValueError(f"Unrecognised date: {value!r}")

    @classmethod
    def calendar_date_labels(cls, start_date, end_date) -> list:
        """Every calendar label from start_date through end_date (inclusive),
        formatted the way the app shows them: '20 July 2026', '1 August 2026'."""
        d   = cls._parse_date(start_date)
        end = cls._parse_date(end_date)
        labels = []
        while d <= end:
            labels.append(f"{d.day} {d.strftime('%B')} {d.year}")
            d += timedelta(days=1)
        return labels

    # ── Footer ───────────────────────────────────────────────────────────────────

    def book_tee_time(self):
        self.tap(L.btn_book_tee_time)
        self.step("iOS: Book Tee Time")

    def verify_book_enabled(self):
        self.expect_present(L.btn_book_tee_time_enabled)
        self.step("iOS: Verify Book Enabled")

    def verify_book_disabled(self):
        self.expect_present(L.btn_book_tee_time_disabled)
        self.step("iOS: Verify Book Disabled")

    # ── Amenities ────────────────────────────────────────────────────────────────

    def verify_amenity(self, name: str):
        self.scroll_to(L.item_amenity % name)
        self.expect_visible(L.item_amenity % name)
        self.step(f"iOS: Verify Amenity: {name}")

    # ── More information ─────────────────────────────────────────────────────────

    def get_info_value(self, key: str) -> str:
        value = self.get_text(L.label_info_value % key)
        self.step(f"iOS: Read Info '{key}'")
        return value

    def verify_info(self, key: str, expected: str):
        self.expect_text(L.label_info_value % key, expected)
        self.step(f"iOS: Verify Info {key} = {expected}")

    # ── Location / about ─────────────────────────────────────────────────────────

    def open_google_maps(self):
        self.tap(L.btn_view_on_google_maps)
        self.step("iOS: View on Google Maps")

    def get_about_description(self) -> str:
        text = self.get_text(L.label_about_description)
        self.step("iOS: Read About Description")
        return text
