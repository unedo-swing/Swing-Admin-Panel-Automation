from SWING_ADMIN_PANEL.pages.base_page import BasePage
from SWING_ADMIN_PANEL.locators.online_bookings_locators import OnlineBookingsLocators


class OnlineBookingsPage(BasePage):

    # ── Sub-menu navigation ────────────────────────────────────────────────────

    def click_driving_range_menu(self):
        self.click(OnlineBookingsLocators.driving_range_menu)
        self.step("Click Driving Range Menu")

    def click_upcoming_finished(self):
        self.click(OnlineBookingsLocators.upcoming_finished_link)
        self.step("Click Upcoming & Finished Sub-Menu")

    def click_cancelled(self):
        self.click(OnlineBookingsLocators.cancelled_link)
        self.step("Click Cancelled Sub-Menu")

    def click_rescheduled(self):
        self.click(OnlineBookingsLocators.rescheduled_link)
        self.step("Click Rescheduled Sub-Menu")

    def click_tee_time(self):
        self.click(OnlineBookingsLocators.tee_time_link)
        self.step("Click Tee Time Sub-Menu")

    def verify_active_menu_label(self, label: str):
        self.expect_text_contains(OnlineBookingsLocators.active_menu, label)
        self.step(f"Verify Active Menu Label: {label}")

    # ── Page load verification ─────────────────────────────────────────────────

    def wait_until_loaded(self, timeout: int = 15_000):
        self.wait_visible(OnlineBookingsLocators.page_title, timeout)
        self.step("Verify Online Bookings - Driving Range Page Loaded")

    def verify_page_title(self):
        self.expect_visible(OnlineBookingsLocators.page_title)
        self.step("Verify Page Title - Driving Range")

    # ── Search ─────────────────────────────────────────────────────────────────

    def search_booking(self, keyword: str):
        self.fill(OnlineBookingsLocators.search_input, keyword)
        self.step(f"Search Booking: {keyword}")

    # ── Date range / Date picker ───────────────────────────────────────────────

    def click_date_range_input(self):
        self.click(OnlineBookingsLocators.date_range_input)
        self.step("Click Date Range Input")

    def click_btn_today(self):
        self.click(OnlineBookingsLocators.btn_today)
        self.step("Click Date Range - Today")

    def click_btn_yesterday(self):
        self.click(OnlineBookingsLocators.btn_yesterday)
        self.step("Click Date Range - Yesterday")

    def click_btn_this_week(self):
        self.click(OnlineBookingsLocators.btn_this_week)
        self.step("Click Date Range - This Week")

    def click_btn_last_week(self):
        self.click(OnlineBookingsLocators.btn_last_week)
        self.step("Click Date Range - Last Week")

    def click_btn_this_month(self):
        self.click(OnlineBookingsLocators.btn_this_month)
        self.step("Click Date Range - This Month")

    def click_btn_last_month(self):
        self.click(OnlineBookingsLocators.btn_last_month)
        self.step("Click Date Range - Last Month")

    def set_date_picker_start(self, date: str):
        self.fill(OnlineBookingsLocators.date_picker_start, date)
        self.step(f"Set Date Picker Start: {date}")

    def set_date_picker_end(self, date: str):
        self.fill(OnlineBookingsLocators.date_picker_end, date)
        self.step(f"Set Date Picker End: {date}")

    def select_month(self, month_value: str):
        self.page.locator(OnlineBookingsLocators.date_picker_month_select).first.select_option(month_value)
        self.step(f"Select Month: {month_value}")

    def select_year(self, year_value: str):
        self.page.locator(OnlineBookingsLocators.date_picker_year_select).first.select_option(year_value)
        self.step(f"Select Year: {year_value}")

    def click_prev_month(self):
        self.click(OnlineBookingsLocators.date_picker_prev_month)
        self.step("Click Date Picker - Previous Month")

    def click_next_month(self):
        self.click(OnlineBookingsLocators.date_picker_next_month)
        self.step("Click Date Picker - Next Month")

    def select_day(self, day: str):
        self.click(OnlineBookingsLocators.date_picker_day % day)
        self.step(f"Select Day: {day}")

    # ── Export ─────────────────────────────────────────────────────────────────

    def click_export(self):
        self.click(OnlineBookingsLocators.btn_export)
        self.step("Click Export Button")

    # ── Upcoming & Finished — table headers ────────────────────────────────────

    def verify_upcoming_table_headers(self):
        self.expect_visible(OnlineBookingsLocators.th_course_booking_time)
        self.expect_visible(OnlineBookingsLocators.th_player_name)
        self.expect_visible(OnlineBookingsLocators.th_bays)
        self.expect_visible(OnlineBookingsLocators.th_balls)
        self.expect_visible(OnlineBookingsLocators.th_rentals_addons)
        self.expect_visible(OnlineBookingsLocators.th_amount)
        self.expect_visible(OnlineBookingsLocators.th_booking_status)
        self.step("Verify Upcoming & Finished Table Headers")

    # ── Upcoming & Finished — table row assertions ─────────────────────────────

    def verify_row_by_player(self, player_name: str):
        self.expect_visible(OnlineBookingsLocators.tbl_row_by_player % player_name)
        self.step(f"Verify Row Exists for Player: {player_name}")

    def verify_col_player_name(self, player_name: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_player_name % player_name)
        self.step(f"Verify Player Name Column: {player_name}")

    def verify_col_bays(self, player_name: str, bays: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_bays % (player_name, bays))
        self.step(f"Verify Bays Column: {bays} for {player_name}")

    def verify_col_balls(self, player_name: str, balls: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_balls % (player_name, balls))
        self.step(f"Verify Balls Column: {balls} for {player_name}")

    def verify_col_balls_time_based(self, player_name: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_balls_time_based % player_name)
        self.step(f"Verify Balls Time Based for {player_name}")

    def verify_col_no_rentals(self, player_name: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_no_rentals % player_name)
        self.step(f"Verify No Rentals for {player_name}")

    def verify_col_rentals(self, player_name: str, rental: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_rentals % (player_name, rental))
        self.step(f"Verify Rentals: {rental} for {player_name}")

    def verify_col_rental_item(self, player_name: str, item: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_rental_item % (player_name, item))
        self.step(f"Verify Rental Item: {item} for {player_name}")

    def verify_col_amount(self, player_name: str, amount: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_amount % (player_name, amount))
        self.step(f"Verify Amount: {amount} for {player_name}")

    def verify_col_booking_status(self, player_name: str, status: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_status % (player_name, status))
        self.step(f"Verify Booking Status: {status} for {player_name}")

    # ── Pagination ─────────────────────────────────────────────────────────────

    def click_pagination_prev(self):
        self.click(OnlineBookingsLocators.pagination_prev)
        self.step("Click Pagination - Previous")

    def click_pagination_next(self):
        self.click(OnlineBookingsLocators.pagination_next)
        self.step("Click Pagination - Next")

    def verify_active_page(self, page_number: str):
        self.expect_text(OnlineBookingsLocators.pagination_active, page_number)
        self.step(f"Verify Active Page: {page_number}")

    def click_page_number(self, page_number: str):
        self.click(OnlineBookingsLocators.pagination_page_number % page_number)
        self.step(f"Click Page Number: {page_number}")

    def set_per_page(self, count: str):
        self.fill(OnlineBookingsLocators.pagination_per_page_input, count)
        self.step(f"Set Items Per Page: {count}")

    def verify_per_page_label(self):
        self.expect_visible(OnlineBookingsLocators.pagination_per_page_label)
        self.step("Verify Each Pages Label Visible")

    # ── Cancelled — table headers ──────────────────────────────────────────────

    def verify_cancelled_table_headers(self):
        self.expect_visible(OnlineBookingsLocators.th_driving_range_cancellation_time)
        self.expect_visible(OnlineBookingsLocators.th_player_name)
        self.expect_visible(OnlineBookingsLocators.th_cancelled_by)
        self.expect_visible(OnlineBookingsLocators.th_refund_amount)
        self.expect_visible(OnlineBookingsLocators.th_refund_status)
        self.step("Verify Cancelled Table Headers")

    def verify_col_cancelled_by(self, player_name: str, cancelled_by: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_cancelled_by % (player_name, cancelled_by))
        self.step(f"Verify Cancelled By: {cancelled_by} for {player_name}")

    def verify_col_refund_amount(self, player_name: str, amount: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_refund_amount % (player_name, amount))
        self.step(f"Verify Refund Amount: {amount} for {player_name}")

    def verify_col_refund_status(self, player_name: str, status: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_refund_status % (player_name, status))
        self.step(f"Verify Refund Status: {status} for {player_name}")

    def verify_col_refund_status_pending(self, player_name: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_refund_status_pending % player_name)
        self.step(f"Verify Refund Status PENDING for {player_name}")

    def verify_col_refund_status_none(self, player_name: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_refund_status_none % player_name)
        self.step(f"Verify No Refund for {player_name}")

    # ── Rescheduled — table headers ────────────────────────────────────────────

    def verify_rescheduled_table_headers(self):
        self.expect_visible(OnlineBookingsLocators.th_driving_range_reschedule_time)
        self.expect_visible(OnlineBookingsLocators.th_player_name)
        self.expect_visible(OnlineBookingsLocators.th_rescheduled_by)
        self.expect_visible(OnlineBookingsLocators.th_reschedule_fee)
        self.step("Verify Rescheduled Table Headers")

    def verify_col_rescheduled_by(self, player_name: str, rescheduled_by: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_rescheduled_by % (player_name, rescheduled_by))
        self.step(f"Verify Rescheduled By: {rescheduled_by} for {player_name}")

    def verify_col_reschedule_fee(self, player_name: str, fee: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_reschedule_fee % (player_name, fee))
        self.step(f"Verify Reschedule Fee: {fee} for {player_name}")

    # ── Tee Time — page load & search ─────────────────────────────────────────

    def wait_tee_time_loaded(self, timeout: int = 15_000):
        self.wait_visible(OnlineBookingsLocators.tee_time_page_title, timeout)
        self.step("Verify Tee Time Page Loaded")

    def verify_tee_time_page_title(self):
        self.expect_visible(OnlineBookingsLocators.tee_time_page_title)
        self.step("Verify Tee Time Page Title")

    def search_tee_time_booking(self, keyword: str):
        self.fill(OnlineBookingsLocators.tee_time_search_input, keyword)
        self.step(f"Search Tee Time Booking: {keyword}")

    def select_tee_time_status(self, status: str):
        self.click(OnlineBookingsLocators.tee_time_status_select)
        self.click(OnlineBookingsLocators.tee_time_status_option % status)
        self.step(f"Select Tee Time Status Filter: {status}")

    def verify_tee_time_course_placeholder(self):
        self.expect_visible(OnlineBookingsLocators.tee_time_course_placeholder)
        self.step("Verify Golf Course Select Placeholder Visible")

    # ── Tee Time — table headers ───────────────────────────────────────────────

    def verify_tee_time_table_headers(self):
        self.expect_visible(OnlineBookingsLocators.th_course_booking_time_tt)
        self.expect_visible(OnlineBookingsLocators.th_no_of_players)
        self.expect_visible(OnlineBookingsLocators.th_amount)
        self.expect_visible(OnlineBookingsLocators.th_payment_link)
        self.expect_visible(OnlineBookingsLocators.th_booking_status)
        self.step("Verify Tee Time Table Headers")

    # ── Tee Time — column assertions ───────────────────────────────────────────

    def verify_col_session_type(self, course: str, date: str, session_type: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_session_type % (course, date, session_type))
        self.step(f"Verify Session Type: {session_type} for {course} on {date}")

    def verify_col_no_of_players(self, course: str, date: str, players: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_no_of_players % (course, date, players))
        self.step(f"Verify No. of Players: {players} for {course} on {date}")

    def verify_col_amount_tt(self, course: str, date: str, amount: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_amount_tt % (course, date, amount))
        self.step(f"Verify Tee Time Amount: {amount} for {course} on {date}")

    def verify_col_status_tt(self, course: str, date: str, status: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_status_tt % (course, date, status))
        self.step(f"Verify Tee Time Status: {status} for {course} on {date}")

    def verify_col_status_upcoming_tt(self, course: str, date: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_status_upcoming_tt % (course, date))
        self.step(f"Verify Status UPCOMING for {course} on {date}")

    def verify_col_status_finished_tt(self, course: str, date: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_status_finished_tt % (course, date))
        self.step(f"Verify Status FINISHED for {course} on {date}")

    def verify_col_status_expired_tt(self, course: str, date: str):
        self.expect_visible(OnlineBookingsLocators.tbl_col_status_expired_tt % (course, date))
        self.step(f"Verify Status EXPIRED for {course} on {date}")

    # ── Date preset helper ─────────────────────────────────────────────────────

    def click_date_preset(self, preset: str):
        presets = {
            "Today":      OnlineBookingsLocators.btn_today,
            "Yesterday":  OnlineBookingsLocators.btn_yesterday,
            "This Week":  OnlineBookingsLocators.btn_this_week,
            "Last Week":  OnlineBookingsLocators.btn_last_week,
            "This Month": OnlineBookingsLocators.btn_this_month,
            "Last Month": OnlineBookingsLocators.btn_last_month,
        }
        self.click(presets[preset])
        self.step(f"Select Date Preset: {preset}")

    # ── Table row — open detail modal ──────────────────────────────────────────

    def click_row_by_player(self, player_name: str):
        self.click(OnlineBookingsLocators.tbl_row_by_player % player_name)
        self.step(f"Click Row to Open Detail - Player: {player_name}")

    # ── Booking detail modal ───────────────────────────────────────────────────

    def verify_modal_opened(self, timeout: int = 10_000):
        self.wait_visible(OnlineBookingsLocators.modal_title, timeout)
        self.step("Verify Online Booking Detail Modal Opened")

    def verify_modal_booking_number(self, booking_number: str):
        self.expect_visible(OnlineBookingsLocators.modal_booking_number % booking_number)
        self.step(f"Verify Modal Booking Number: #{booking_number}")

    def verify_modal_booking_status(self, status: str):
        self.expect_visible(OnlineBookingsLocators.modal_booking_status_badge % status)
        self.step(f"Verify Modal Booking Status: {status}")

    def verify_modal_golf_course(self, course: str):
        self.expect_visible(OnlineBookingsLocators.modal_golf_course % course)
        self.step(f"Verify Modal Golf Course: {course}")

    def verify_modal_date(self, date: str):
        self.expect_visible(OnlineBookingsLocators.modal_date % date)
        self.step(f"Verify Modal Booking Date: {date}")

    def verify_modal_times(self, times: str):
        self.expect_visible(OnlineBookingsLocators.modal_times % times)
        self.step(f"Verify Modal Booking Times: {times}")

    def verify_modal_bays(self, bays: str):
        self.expect_visible(OnlineBookingsLocators.modal_bays % bays)
        self.step(f"Verify Modal Bays: {bays}")

    def verify_modal_bay_type(self, bay_type: str):
        self.expect_visible(OnlineBookingsLocators.modal_bay_type % bay_type)
        self.step(f"Verify Modal Bay Type: {bay_type}")

    def verify_modal_player_name(self, player_name: str):
        self.expect_visible(OnlineBookingsLocators.modal_player_name % player_name)
        self.step(f"Verify Modal Player Name: {player_name}")

    def verify_modal_phone_number(self, phone: str):
        self.expect_visible(OnlineBookingsLocators.modal_phone_number % phone)
        self.step(f"Verify Modal Phone Number: {phone}")

    def verify_modal_email(self, email: str):
        self.expect_visible(OnlineBookingsLocators.modal_email % email)
        self.step(f"Verify Modal Email: {email}")

    def verify_modal_items_section(self):
        self.expect_visible(OnlineBookingsLocators.modal_items_title)
        self.step("Verify Modal Items Section Visible")

    def verify_modal_item(self, item_name: str, item_price: str):
        self.expect_visible(OnlineBookingsLocators.modal_item_name % item_name)
        self.expect_visible(OnlineBookingsLocators.modal_item_price % item_price)
        self.step(f"Verify Modal Item: {item_name} - {item_price}")

    def verify_modal_notes_section(self):
        self.expect_visible(OnlineBookingsLocators.modal_notes_title)
        self.step("Verify Modal Notes Section Visible")

    def verify_modal_assigned_bays_section(self):
        self.expect_visible(OnlineBookingsLocators.modal_assigned_bays_title)
        self.step("Verify Modal Assigned Bays Section Visible")

    def verify_modal_payment_summary_section(self):
        self.expect_visible(OnlineBookingsLocators.modal_payment_summary_title)
        self.step("Verify Modal Payment Summary Section Visible")

    def verify_modal_payment_status(self, status: str):
        self.expect_visible(OnlineBookingsLocators.modal_payment_status_badge % status)
        self.step(f"Verify Modal Payment Status: {status}")

    def verify_modal_subtotal(self, amount: str):
        self.expect_visible(OnlineBookingsLocators.modal_subtotal % amount)
        self.step(f"Verify Modal Subtotal: {amount}")

    def verify_modal_total(self, amount: str):
        self.expect_visible(OnlineBookingsLocators.modal_total % amount)
        self.step(f"Verify Modal Total: {amount}")

    def click_modal_download_receipt(self):
        self.click(OnlineBookingsLocators.modal_download_receipt_btn)
        self.step("Click Download Receipt")

    def click_modal_more_actions(self):
        self.click(OnlineBookingsLocators.modal_more_actions_btn)
        self.step("Click More Actions")

    def click_modal_send_email_notification(self):
        self.click(OnlineBookingsLocators.modal_send_email_notification)
        self.step("Click Send Email Notification")

    def click_modal_done(self):
        self.click(OnlineBookingsLocators.modal_done_btn)
        self.step("Click Done - Close Detail Modal")

    def click_modal_close(self):
        self.click(OnlineBookingsLocators.modal_close_btn)
        self.step("Click X - Close Detail Modal")
