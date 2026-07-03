from SWING_ADMIN_PANEL.pages.base_page import BasePage
from SWING_ADMIN_PANEL.locators.tournament_locators import TournamentLocators


class TournamentPage(BasePage):

    # ══════════════════════════════════════════════════════════════════════════
    # Tournament Sidebar Menu
    # ══════════════════════════════════════════════════════════════════════════

    def click_menu_tournament_list(self):
        self.click(TournamentLocators.tournament_menu_tournament_list)
        self.step("Click Tournament Menu - Tournament List")

    def click_menu_registration_list(self):
        self.click(TournamentLocators.tournament_menu_registration_list)
        self.step("Click Tournament Menu - Registration List")

    def click_menu_sponsors(self):
        self.click(TournamentLocators.tournament_menu_sponsors)
        self.step("Click Tournament Menu - Sponsors")

    def click_menu_sponsors_list(self):
        self.click(TournamentLocators.tournament_menu_sponsors_list)
        self.step("Click Tournament Menu - Sponsors List")

    def click_menu_sponsors_request(self):
        self.click(TournamentLocators.tournament_menu_sponsors_request)
        self.step("Click Tournament Menu - Sponsors Request")

    def click_menu_tournament_request(self):
        self.click(TournamentLocators.tournament_menu_tournament_request)
        self.step("Click Tournament Menu - Tournament Request")

    def verify_active_menu(self, menu_text: str):
        self.expect_text_contains(TournamentLocators.tournament_menu_active, menu_text)
        self.step(f"Verify Active Menu: {menu_text}")

    # ══════════════════════════════════════════════════════════════════════════
    # Tournament List Page
    # ══════════════════════════════════════════════════════════════════════════

    def wait_until_loaded(self, timeout: int = 15_000):
        self.wait_visible(TournamentLocators.th_tournament_name, timeout)
        self.step("Verify Tournament List Page Loaded")

    def search_tournament(self, keyword: str):
        self.fill(TournamentLocators.tournament_search_input, keyword)
        self.step(f"Search Tournament: {keyword}")

    def click_create_tournament(self):
        self.click(TournamentLocators.tournament_create_btn)
        self.step("Click Create New Tournament")

    def verify_empty_state(self):
        self.expect_visible(TournamentLocators.tournament_empty_state)
        self.step("Verify Tournament Empty State")

    # ── Status filter ──────────────────────────────────────────────────────────

    def click_status_filter(self):
        self.click(TournamentLocators.tournament_status_filter_btn)
        self.step("Click Status Filter Dropdown")

    def filter_all_status(self):
        self.click(TournamentLocators.tournament_status_filter_btn)
        self.click(TournamentLocators.tournament_filter_all_status_label)
        self.step("Filter by All Status")

    def filter_open(self):
        self.click(TournamentLocators.tournament_status_filter_btn)
        self.click(TournamentLocators.tournament_filter_open_label)
        self.step("Filter by Status: Open")

    def filter_closed(self):
        self.click(TournamentLocators.tournament_status_filter_btn)
        self.click(TournamentLocators.tournament_filter_closed_label)
        self.step("Filter by Status: Closed")

    def filter_finished(self):
        self.click(TournamentLocators.tournament_status_filter_btn)
        self.click(TournamentLocators.tournament_filter_finished_label)
        self.step("Filter by Status: Finished")

    def filter_draft(self):
        self.click(TournamentLocators.tournament_status_filter_btn)
        self.click(TournamentLocators.tournament_filter_draft_label)
        self.step("Filter by Status: Draft")

    # ── Table headers ──────────────────────────────────────────────────────────

    def verify_table_headers(self):
        self.expect_visible(TournamentLocators.th_tournament_name)
        self.expect_visible(TournamentLocators.th_tournament_date)
        self.expect_visible(TournamentLocators.th_tournament_status)
        self.expect_visible(TournamentLocators.th_no_of_registrations)
        self.expect_visible(TournamentLocators.th_tournament_link)
        self.expect_visible(TournamentLocators.th_share_report)
        self.step("Verify Tournament Table Headers")

    # ── Table row assertions ───────────────────────────────────────────────────

    def verify_row_by_name(self, tournament_name: str):
        self.expect_visible(TournamentLocators.tournament_tbl_row_by_name % tournament_name)
        self.step(f"Verify Row Exists: {tournament_name}")

    def verify_col_name(self, tournament_name: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_name % (tournament_name, tournament_name))
        self.step(f"Verify Tournament Name Column: {tournament_name}")

    def verify_col_date(self, tournament_name: str, date: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_date % (tournament_name, date))
        self.step(f"Verify Tournament Date: {date}")

    def verify_col_status(self, tournament_name: str, status: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_status % (tournament_name, status))
        self.step(f"Verify Tournament Status: {status}")

    def verify_col_status_open(self, tournament_name: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_status_open % tournament_name)
        self.step(f"Verify Status OPEN: {tournament_name}")

    def verify_col_status_ongoing(self, tournament_name: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_status_ongoing % tournament_name)
        self.step(f"Verify Status ONGOING: {tournament_name}")

    def verify_col_status_finished(self, tournament_name: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_status_finished % tournament_name)
        self.step(f"Verify Status FINISHED: {tournament_name}")

    def verify_col_registrations(self, tournament_name: str, count: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_registrations % (tournament_name, count))
        self.step(f"Verify No. of Registrations: {count}")

    def verify_col_link(self, tournament_name: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_link % tournament_name)
        self.step(f"Verify Tournament Link Visible for: {tournament_name}")

    def verify_col_share(self, tournament_name: str):
        self.expect_visible(TournamentLocators.tournament_tbl_col_share % tournament_name)
        self.step(f"Verify Share Column for: {tournament_name}")

    # ── Action dropdown ────────────────────────────────────────────────────────

    def click_action_dropdown(self, tournament_name: str):
        self.click(TournamentLocators.tournament_tbl_col_action_dropdown % tournament_name)
        self.step(f"Click Action Dropdown for: {tournament_name}")

    def click_action_report(self, tournament_name: str):
        self.click(TournamentLocators.tournament_tbl_col_action_dropdown % tournament_name)
        self.click(TournamentLocators.tournament_tbl_action_report % tournament_name)
        self.step(f"Click Tournament Report: {tournament_name}")

    def click_action_edit(self, tournament_name: str):
        self.click(TournamentLocators.tournament_tbl_col_action_dropdown % tournament_name)
        self.click(TournamentLocators.tournament_tbl_action_edit % tournament_name)
        self.step(f"Click Edit Tournament: {tournament_name}")

    def click_action_view(self, tournament_name: str):
        self.click(TournamentLocators.tournament_tbl_col_action_dropdown % tournament_name)
        self.click(TournamentLocators.tournament_tbl_action_view % tournament_name)
        self.step(f"Click View Tournament: {tournament_name}")

    # ══════════════════════════════════════════════════════════════════════════
    # Create / Edit Tournament — Header & Sidebar
    # ══════════════════════════════════════════════════════════════════════════

    def verify_create_tournament_form(self, timeout: int = 10_000):
        self.wait_visible(TournamentLocators.create_tournament_title, timeout)
        self.step("Verify Create New Tournament Form Opened")

    def click_close_create_tournament(self):
        self.click(TournamentLocators.create_tournament_close_btn)
        self.step("Click Close - Create Tournament")

    def click_save_as_draft(self):
        self.click(TournamentLocators.create_tournament_save_draft_btn)
        self.step("Click Save as a Draft")

    def click_save_and_publish(self):
        self.click(TournamentLocators.create_tournament_save_publish_btn)
        self.step("Click Save & Publish Tournament")

    # ── Create tournament sidebar ──────────────────────────────────────────────

    def click_create_menu_details(self):
        self.click(TournamentLocators.create_tournament_menu_details)
        self.step("Click Create Menu - Tournament Details")

    def click_create_menu_organizer(self):
        self.click(TournamentLocators.create_tournament_menu_organizer)
        self.step("Click Create Menu - Organizer & Sponsors")

    def click_create_menu_questions(self):
        self.click(TournamentLocators.create_tournament_menu_questions)
        self.step("Click Create Menu - Question List")

    def click_create_menu_pricing(self):
        self.click(TournamentLocators.create_tournament_menu_pricing)
        self.step("Click Create Menu - Pricing & Slots")

    def verify_create_menu_active(self, menu_text: str):
        self.expect_text_contains(TournamentLocators.create_tournament_menu_active, menu_text)
        self.step(f"Verify Create Menu Active: {menu_text}")

    # ══════════════════════════════════════════════════════════════════════════
    # Tournament Details — Information
    # ══════════════════════════════════════════════════════════════════════════

    def verify_tournament_info_section(self):
        self.expect_visible(TournamentLocators.tournament_info_title)
        self.step("Verify Tournament Information Section Visible")

    def fill_tournament_name(self, name: str):
        self.fill(TournamentLocators.tournament_name_input, name)
        self.step(f"Fill Tournament Name: {name}")

    def fill_venue_name(self, venue: str):
        self.fill(TournamentLocators.tournament_venue_name_input, venue)
        self.step(f"Fill Venue Name: {venue}")

    def click_add_venue_location(self):
        self.click(TournamentLocators.tournament_venue_add_location_btn)
        self.step("Click Add Venue Location")

    def set_tournament_date(self, date: str):
        self.fill(TournamentLocators.tournament_date_input, date)
        self.step(f"Set Tournament Date: {date}")

    def set_starting_time(self, time: str):
        self.fill(TournamentLocators.tournament_starting_time_input, time)
        self.step(f"Set Starting Time: {time}")

    def select_starting_type(self, starting_type: str):
        self.click(TournamentLocators.tournament_starting_type_select)
        self.click(TournamentLocators.tournament_starting_type_option % starting_type)
        self.step(f"Select Starting Type: {starting_type}")

    def set_registration_deadline_date(self, date: str):
        self.fill(TournamentLocators.tournament_reg_deadline_date_input, date)
        self.step(f"Set Registration Deadline Date: {date}")

    def set_registration_deadline_time(self, time: str):
        self.fill(TournamentLocators.tournament_reg_deadline_time_input, time)
        self.step(f"Set Registration Deadline Time: {time}")

    def set_finish_date(self, date: str):
        self.fill(TournamentLocators.tournament_finish_date_input, date)
        self.step(f"Set Tournament Finish Date: {date}")

    def set_finish_time(self, time: str):
        self.fill(TournamentLocators.tournament_finish_time_input, time)
        self.step(f"Set Tournament Finish Time: {time}")

    # ── Tournament photos ──────────────────────────────────────────────────────

    def verify_photos_section(self):
        self.expect_visible(TournamentLocators.tournament_photos_title)
        self.step("Verify Tournament Photos Section Visible")

    def upload_cover_photo(self, file_path: str):
        self.upload_file(TournamentLocators.tournament_cover_photo_input, file_path)
        self.step("Upload Tournament Cover Photo")

    def upload_photo(self, slot_id: str, file_path: str):
        self.upload_file(TournamentLocators.tournament_photo_upload_input % slot_id, file_path)
        self.step(f"Upload Tournament Photo (slot: {slot_id})")

    # ── Flight arrangement ─────────────────────────────────────────────────────

    def verify_flight_arrangement_section(self):
        self.expect_visible(TournamentLocators.flight_arrangement_title)
        self.step("Verify Flight Arrangement Section Visible")

    def fill_number_of_flights(self, count: str):
        self.fill(TournamentLocators.flight_number_of_flights_input, count)
        self.step(f"Fill Number of Flights: {count}")

    def toggle_see_flight_arrangement(self):
        self.click(TournamentLocators.flight_see_arrangement_toggle)
        self.step("Toggle Allow Players to See Flight Arrangement")

    def toggle_select_flight(self):
        self.click(TournamentLocators.flight_select_flight_toggle)
        self.step("Toggle Allow Players to Select Flight")

    # ── More tournament settings ───────────────────────────────────────────────

    def verify_more_settings_section(self):
        self.expect_visible(TournamentLocators.more_tournament_settings_title)
        self.step("Verify More Tournament Settings Section Visible")

    def toggle_show_on_app(self):
        self.click(TournamentLocators.tournament_show_on_app_toggle)
        self.step("Toggle Show Tournament on App")

    def toggle_checkin_system(self):
        self.click(TournamentLocators.tournament_checkin_toggle)
        self.step("Toggle Enable Check-in System")

    def toggle_scoring_leaderboard(self):
        self.click(TournamentLocators.tournament_scoring_toggle)
        self.step("Toggle Enable Scoring & Leaderboard")

    # ── Additional information ─────────────────────────────────────────────────

    def verify_additional_info_section(self):
        self.expect_visible(TournamentLocators.additional_info_title)
        self.step("Verify Additional Information Section Visible")

    def fill_tournament_rundown(self, text: str):
        self.click(TournamentLocators.tournament_rundown_editor)
        self.fill(TournamentLocators.tournament_rundown_editor, text)
        self.step("Fill Tournament & Event Rundown")

    def fill_tournament_terms(self, text: str):
        self.click(TournamentLocators.tournament_terms_editor)
        self.fill(TournamentLocators.tournament_terms_editor, text)
        self.step("Fill Tournament Terms & Conditions")

    # ══════════════════════════════════════════════════════════════════════════
    # Organizer & Sponsors
    # ══════════════════════════════════════════════════════════════════════════

    def verify_organizer_section(self):
        self.expect_visible(TournamentLocators.organizer_info_title)
        self.step("Verify Organizer Information Section Visible")

    def fill_organizer_name(self, name: str):
        self.fill(TournamentLocators.organizer_name_input, name)
        self.step(f"Fill Organizer Name: {name}")

    def fill_organizer_info(self, text: str):
        self.click(TournamentLocators.organizer_info_editor)
        self.fill(TournamentLocators.organizer_info_editor, text)
        self.step("Fill Organizer Information")

    def upload_organizer_logo(self, file_path: str):
        self.upload_file(TournamentLocators.organizer_logo_input, file_path)
        self.step("Upload Organizer Logo")

    # ── Call-to-actions ────────────────────────────────────────────────────────

    def fill_cta_label(self, label: str, nth: int = 1):
        self.fill(TournamentLocators.organizer_cta_label_input_nth % nth, label)
        self.step(f"Fill CTA Label (#{nth}): {label}")

    def fill_cta_url(self, url: str, nth: int = 1):
        self.fill(TournamentLocators.organizer_cta_url_input_nth % nth, url)
        self.step(f"Fill CTA URL (#{nth}): {url}")

    def click_add_cta(self):
        self.click(TournamentLocators.organizer_cta_add_btn)
        self.step("Click Add Another CTA")

    def click_delete_cta(self, nth: int = 1):
        self.click(TournamentLocators.organizer_cta_delete_btn_nth % nth)
        self.step(f"Click Delete CTA (#{nth})")

    # ── Sponsors ───────────────────────────────────────────────────────────────

    def verify_sponsors_section(self):
        self.expect_visible(TournamentLocators.sponsors_list_title)
        self.step("Verify Sponsors & Supports List Section Visible")

    def click_select_sponsors(self):
        self.click(TournamentLocators.sponsors_select_btn)
        self.step("Click Select Sponsors")

    def click_add_new_sponsor(self):
        self.click(TournamentLocators.sponsors_add_new_btn)
        self.step("Click Add New Sponsor")

    # ── Select Sponsors modal ──────────────────────────────────────────────────

    def verify_select_sponsors_modal(self, timeout: int = 10_000):
        self.wait_visible(TournamentLocators.select_sponsors_modal_title, timeout)
        self.step("Verify Select Sponsors Modal Opened")

    def close_select_sponsors_modal(self):
        self.click(TournamentLocators.select_sponsors_modal_close_btn)
        self.step("Close Select Sponsors Modal")

    def search_sponsor(self, keyword: str):
        self.fill(TournamentLocators.select_sponsors_search_input, keyword)
        self.step(f"Search Sponsor: {keyword}")

    def select_sponsor_by_name(self, sponsor_name: str):
        self.click(TournamentLocators.select_sponsors_item_checkbox % sponsor_name)
        self.step(f"Select Sponsor: {sponsor_name}")

    def click_save_sponsor_selection(self):
        self.click(TournamentLocators.select_sponsors_save_btn)
        self.step("Click Save Sponsor Selection")

    def click_cancel_sponsor_selection(self):
        self.click(TournamentLocators.select_sponsors_cancel_btn)
        self.step("Click Cancel Sponsor Selection")

    # ── Add New Sponsor modal ──────────────────────────────────────────────────

    def verify_add_sponsor_modal(self, timeout: int = 10_000):
        self.wait_visible(TournamentLocators.add_sponsor_modal_title, timeout)
        self.step("Verify Add New Sponsor Modal Opened")

    def close_add_sponsor_modal(self):
        self.click(TournamentLocators.add_sponsor_modal_close_btn)
        self.step("Close Add New Sponsor Modal")

    def fill_sponsor_name(self, name: str):
        self.fill(TournamentLocators.add_sponsor_name_input, name)
        self.step(f"Fill Sponsor Name: {name}")

    def fill_sponsor_link(self, url: str):
        self.fill(TournamentLocators.add_sponsor_link_input, url)
        self.step(f"Fill Sponsor Link: {url}")

    def upload_sponsor_logo(self, file_path: str):
        self.upload_file(TournamentLocators.add_sponsor_logo_input, file_path)
        self.step("Upload Sponsor Logo")

    def click_save_new_sponsor(self):
        self.click(TournamentLocators.add_sponsor_save_btn)
        self.step("Click Save Sponsor")

    def click_cancel_new_sponsor(self):
        self.click(TournamentLocators.add_sponsor_cancel_btn)
        self.step("Click Cancel - Add New Sponsor")

    # ══════════════════════════════════════════════════════════════════════════
    # Question List — Built-in Questions
    # ══════════════════════════════════════════════════════════════════════════

    def verify_builtin_questions_section(self):
        self.expect_visible(TournamentLocators.builtin_questions_title)
        self.step("Verify Built-in Questions Section Visible")

    def toggle_ask_gender(self):
        self.click(TournamentLocators.builtin_ask_gender_toggle)
        self.step("Toggle Ask Gender")

    def toggle_ask_birthdate(self):
        self.click(TournamentLocators.builtin_ask_birthdate_toggle)
        self.step("Toggle Ask Birthdate")

    def toggle_ask_golf_experience(self):
        self.click(TournamentLocators.builtin_ask_golf_exp_toggle)
        self.step("Toggle Ask Golf Experience")

    def toggle_ask_player_category(self):
        self.click(TournamentLocators.builtin_ask_player_category_toggle)
        self.step("Toggle Ask Player Category")

    def fill_player_category(self, category: str, nth: int = 1):
        self.fill(TournamentLocators.builtin_category_input_nth % nth, category)
        self.step(f"Fill Player Category (#{nth}): {category}")

    def click_add_player_category(self):
        self.click(TournamentLocators.builtin_category_add_btn)
        self.step("Click Add Another Category")

    def click_delete_player_category(self, nth: int = 1):
        self.click(TournamentLocators.builtin_category_delete_btn_nth % nth)
        self.step(f"Click Delete Player Category (#{nth})")

    # ══════════════════════════════════════════════════════════════════════════
    # Question List — Custom Questions
    # ══════════════════════════════════════════════════════════════════════════

    def verify_custom_questions_section(self):
        self.expect_visible(TournamentLocators.custom_questions_title)
        self.step("Verify Custom Questions Section Visible")

    def click_add_question(self):
        self.click(TournamentLocators.custom_question_add_btn)
        self.step("Click Add Question")

    def select_question_type(self, question_type: str):
        self.click(TournamentLocators.custom_question_type_select)
        self.click(TournamentLocators.custom_question_type_selected_value % question_type)
        self.step(f"Select Question Type: {question_type}")

    def fill_question_text(self, question: str):
        self.fill(TournamentLocators.custom_question_input, question)
        self.step(f"Fill Question: {question}")

    def toggle_question_required(self):
        self.click(TournamentLocators.custom_question_required_toggle)
        self.step("Toggle Question Required")

    def upload_question_image(self, file_path: str):
        self.upload_file(TournamentLocators.custom_question_image_input, file_path)
        self.step("Upload Question Image")

    def click_delete_question(self):
        self.click(TournamentLocators.custom_question_delete_btn)
        self.step("Click Delete Question")

    def click_move_question_up(self):
        self.click(TournamentLocators.custom_question_move_up_btn)
        self.step("Click Move Question Up")

    def click_move_question_down(self):
        self.click(TournamentLocators.custom_question_move_down_btn)
        self.step("Click Move Question Down")

    # ══════════════════════════════════════════════════════════════════════════
    # Pricing & Slots
    # ══════════════════════════════════════════════════════════════════════════

    def verify_open_slots_section(self):
        self.expect_visible(TournamentLocators.open_slots_title)
        self.step("Verify Open Slots Section Visible")

    def fill_open_slots(self, count: str):
        self.fill(TournamentLocators.open_slots_input, count)
        self.step(f"Fill Open Players Slot: {count}")

    def verify_price_info_section(self):
        self.expect_visible(TournamentLocators.price_info_title)
        self.step("Verify Price Information Section Visible")

    def select_price_settings(self, option: str):
        self.click(TournamentLocators.price_settings_select)
        self.click(TournamentLocators.price_settings_selected_value % option)
        self.step(f"Select Price Settings: {option}")

    def verify_price_settings_selected(self, option: str):
        self.expect_visible(TournamentLocators.price_settings_selected_value % option)
        self.step(f"Verify Price Settings Selected: {option}")

    def fill_registration_price(self, amount: str):
        self.fill(TournamentLocators.tournament_reg_price_input, amount)
        self.step(f"Fill Tournament Registration Price: {amount}")
