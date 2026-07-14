import io
from datetime import datetime, timedelta

from PIL import Image
from appium.webdriver.common.appiumby import AppiumBy

from pages.ios.base_page import BasePage
from locators.ios.driving_range.driving_range_details_locators import DrivingRangeDetailsLocators as L


class DrivingRangeDetailsPage(BasePage):
    """Native app — Driving range details / booking screen.

    Locators parameterised by `%s` take the venue name, a month label, a date,
    a bay type, a duration, etc. — pass the value the method needs.
    """

    # ── Header ───────────────────────────────────────────────────────────────────

    def wait_until_loaded(self):
        self.wait_visible(L.title_driving_range_details)
        self.step("iOS: Driving Range Details Loaded")

    def go_back(self):
        self.tap(L.btn_back)
        self.step("iOS: Back from Driving Range Details")

    def share(self):
        self.tap(L.btn_share)
        self.step("iOS: Share Driving Range")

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
        self.step(f"iOS: Verify Promo Visible: {promo_text}")

    def open_first_promo(self):
        self.tap(L.card_promo_first)
        self.step("iOS: Open First Promo")

    def get_promo_status(self, promo_text: str) -> str:
        status = self.get_text(L.btn_promo_status % promo_text)
        self.step(f"iOS: Read Promo Status: {promo_text}")
        return status

    def see_all_promos(self):
        self.tap(L.btn_see_all_promo)
        self.step("iOS: See All Promos")

    def verify_cashback_banner(self):
        self.expect_visible(L.label_cashback_banner)
        self.step("iOS: Verify Cashback Banner")

    # ── Date picker ──────────────────────────────────────────────────────────────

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
        self.expect_visible(L.label_maintenance_notice % notice_text)
        self.step(f"iOS: Verify Maintenance Notice: {notice_text}")

    # ── Bay type tabs ────────────────────────────────────────────────────────────

    def select_bay_type(self, bay_type: str):
        """bay_type = 'Regular' | 'VIP' | 'VVIP' | 'Suites' (or any tab label)."""
        self.tap(L.tab_bay_type % bay_type)
        self.step(f"iOS: Select Bay Type: {bay_type}")

    # ── Time & duration ──────────────────────────────────────────────────────────

    def verify_time_duration_section(self):
        self.expect_visible(L.label_select_time_duration)
        self.step("iOS: Verify Select Time & Duration Section")

    def verify_time_duration_closed(self, timeout: int = 5):
        assert not self.is_visible(L.label_select_time_duration, timeout), (
            "Expected 'Select time & duration' to be closed/hidden but it was visible"
        )
        self.step("iOS: Verify Select Time & Duration Closed")

    def select_time_slot(self, slot: str):
        self.tap(L.slot_time % slot)
        self.step(f"iOS: Select Time Slot: {slot}")

    # ── Slot availability (brightness of the slot TEXT) ───────────────────────────
    # A disabled slot renders as light-gray text; an enabled slot as near-black
    # text. We sample the DARKEST pixels of the cell (the glyph strokes) rather
    # than one center pixel — a single pixel usually lands on the white
    # background and can't tell an enabled cell from a disabled one.
    SLOT_THRESHOLD = 120   # darkest-pixel value above this ⇒ gray ⇒ disabled

    def _slot_brightness(self, time_text: str) -> float:
        """Mean brightness (0–255) of the darkest ~5% of the slot cell — i.e. the
        text pixels. Low ⇒ dark/black text (enabled); high ⇒ gray text (disabled)."""
        self.scroll_to(L.slot_time % time_text)
        el = self.driver.find_element(AppiumBy.XPATH, L.slot_time % time_text)
        img = Image.open(io.BytesIO(el.screenshot_as_png)).convert("L")  # grayscale
        pixels = sorted(img.getdata())
        darkest = pixels[: max(1, len(pixels) // 20)]   # darkest 5% = the glyphs
        return sum(darkest) / len(darkest)

    def is_slot_disabled(self, time_text: str, threshold: float = None) -> bool:
        """True when the slot's text is gray (brighter than the threshold)."""
        threshold = self.SLOT_THRESHOLD if threshold is None else threshold
        return self._slot_brightness(time_text) > threshold

    def verify_slot_disabled(self, time_text: str, threshold: float = None):
        threshold = self.SLOT_THRESHOLD if threshold is None else threshold
        brightness = self._slot_brightness(time_text)
        assert brightness > threshold, (
            f"Expected slot '{time_text}' to be DISABLED/gray (text brightness > "
            f"{threshold}) but measured {brightness:.1f}"
        )
        self.step(f"iOS: Verify Slot Disabled: {time_text}")

    def verify_slot_enabled(self, time_text: str, threshold: float = None):
        threshold = self.SLOT_THRESHOLD if threshold is None else threshold
        brightness = self._slot_brightness(time_text)
        assert brightness <= threshold, (
            f"Expected slot '{time_text}' to be ENABLED/dark (text brightness <= "
            f"{threshold}) but measured {brightness:.1f}"
        )
        self.step(f"iOS: Verify Slot Enabled: {time_text}")

    # ── Operational-time boundary ─────────────────────────────────────────────────

    @staticmethod
    def last_bookable_slot(close_time: str, min_duration_min: int = 60) -> str:
        close = datetime.strptime(str(close_time), "%H:%M")
        return (close - timedelta(minutes=min_duration_min)).strftime("%H:%M")

    @staticmethod
    def _slot_times(start_time: str, end_time: str, interval_min: int = 30) -> list:
        t   = datetime.strptime(str(start_time), "%H:%M")
        end = datetime.strptime(str(end_time), "%H:%M")
        slots = []
        while t <= end:
            slots.append(t.strftime("%H:%M"))
            t += timedelta(minutes=interval_min)
        return slots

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
        d   = cls._parse_date(start_date)
        end = cls._parse_date(end_date)
        labels = []
        while d <= end:
            labels.append(f"{d.day} {d.strftime('%B')} {d.year}")
            d += timedelta(days=1)
        return labels

    def verify_slot_boundary(self, start_time: str, end_time: str,
                             boundary_min: int = 60, interval_min: int = 30):
        last = self.last_bookable_slot(end_time, boundary_min)
        for slot in self._slot_times(start_time, last, interval_min):
            self.verify_slot_enabled(slot)
        first_disabled = (datetime.strptime(last, "%H:%M")
                          + timedelta(minutes=interval_min)).strftime("%H:%M")
        self.verify_slot_disabled(first_disabled)

    def verify_disabled_range(self, start_time: str, end_time: str,
                              interval_min: int = 60):
        t    = datetime.strptime(str(start_time), "%H:%M")
        stop = datetime.strptime(str(end_time), "%H:%M")
        while t <= stop:
            self.verify_slot_disabled(t.strftime("%H:%M"))
            t += timedelta(minutes=interval_min)

    def select_duration(self, duration: str):
        """duration = '60 min' | '120 min' | '180 min' | '240 min'."""
        self.tap(L.option_duration % duration)
        self.step(f"iOS: Select Duration: {duration}")
    
    def verify_message_unavailability(self, notice_text):
        self.is_present(L.label_maintenance_notice % notice_text)
        self.scroll_to(L.label_maintenance_notice % notice_text)
        self.expect_visible(L.label_maintenance_notice % notice_text)
        self.step(f"iOS: Verify Maintenance Notice: {notice_text}")

    # ── Price list ───────────────────────────────────────────────────────────────

    def get_price_row(self, minutes_label: str) -> str:
        """minutes_label e.g. '60 minutes'."""
        price = self.get_text(L.label_price_row % minutes_label)
        self.step(f"iOS: Read Price Row: {minutes_label}")
        return price

    def see_complete_pricelist(self):
        self.tap(L.btn_see_complete_pricelist)
        self.step("iOS: See Complete Pricelist")

    def see_bay_profile(self):
        self.tap(L.btn_see_bay_profile)
        self.step("iOS: See Bay Profile")

    # ── Location ─────────────────────────────────────────────────────────────────

    def get_location_address(self) -> str:
        text = self.get_text(L.label_location_address)
        self.step("iOS: Read Location Address")
        return text

    def open_google_maps(self):
        self.tap(L.btn_view_on_google_maps)
        self.step("iOS: View on Google Maps")

    # ── Footer ───────────────────────────────────────────────────────────────────

    def book_driving_range(self):
        self.tap(L.btn_book_driving_range)
        self.step("iOS: Book Driving Range")

    def verify_book_enabled(self):
        self.expect_present(L.btn_book_driving_range_enabled)
        self.step("iOS: Verify Book Enabled")

    def verify_book_disabled(self):
        self.expect_present(L.btn_book_driving_range_disabled)
        self.step("iOS: Verify Book Disabled")
