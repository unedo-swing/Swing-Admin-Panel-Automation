class OnlineBookingsLocators:

    # Driving Range section
    driving_range_menu     = "//a[.//span[normalize-space(text())='Driving range']]"

    # Sub-menu items
    upcoming_finished_link = "//a[.//span[normalize-space(text())='Upcoming & finished']]"
    cancelled_link         = "//a[.//span[normalize-space(text())='Cancelled']]"
    rescheduled_link       = "//a[.//span[normalize-space(text())='Rescheduled']]"
    tee_time_link          = "//a[.//span[normalize-space(text())='Tee time']]"

    # Active menu item
    active_menu            = "//a[contains(@class,'active')]//span"

    # By href
    upcoming_by_href       = "//a[contains(@href,'driving-range') and contains(@href,'UPCOMING')]"
    cancelled_by_href      = "//a[contains(@href,'cancellation') and contains(@href,'CANCELLED')]"
    rescheduled_by_href    = "//a[contains(@href,'rescheduled') and contains(@href,'RESCHEDULED')]"
    tee_time_by_href       = "//a[@href='/id/online-bookings/tee-time']"

    # Siblings — Cancelled is following-sibling div of Upcoming
    cancelled_after_upcoming = "//a[.//span[normalize-space(text())='Upcoming & finished']]/ancestor::div[1]/following-sibling::div[1]//a"
    rescheduled_after_upcoming = "//a[.//span[normalize-space(text())='Upcoming & finished']]/ancestor::div[1]/following-sibling::div[2]//a"

    # Parent container of all sub-menu items
    submenu_container      = "//a[.//span[normalize-space(text())='Driving range']]/following-sibling::div"
    
    
    # ── Page title ────────────────────────────────────────────────────────────────
    page_title                  = "//p[normalize-space(text())='Driving Range']"

    # ── Search input ──────────────────────────────────────────────────────────────
    search_input                = "//input[contains(@placeholder,'Find player or booking ID')]"

    # ── Date range input ──────────────────────────────────────────────────────────
    date_range_input            = "//input[@value='19/05/2026  to  18/06/2026']"

    # ── Date picker static range buttons ─────────────────────────────────────────
    btn_today                   = "//span[@class='rdrStaticRangeLabel' and normalize-space(text())='Today']"
    btn_yesterday               = "//span[@class='rdrStaticRangeLabel' and normalize-space(text())='Yesterday']"
    btn_this_week               = "//span[@class='rdrStaticRangeLabel' and normalize-space(text())='This Week']"
    btn_last_week               = "//span[@class='rdrStaticRangeLabel' and normalize-space(text())='Last Week']"
    btn_this_month              = "//span[@class='rdrStaticRangeLabel' and normalize-space(text())='This Month']"
    btn_last_month              = "//span[@class='rdrStaticRangeLabel' and normalize-space(text())='Last Month']"

    # ── Date picker — start & end date input ──────────────────────────────────────
    date_picker_start           = "//input[@placeholder='Early']"
    date_picker_end             = "//input[@placeholder='Continuous']"

    # ── Date picker — month & year selector ──────────────────────────────────────
    date_picker_month_select    = "//span[@class='rdrMonthPicker']//select"
    date_picker_year_select     = "//span[@class='rdrYearPicker']//select"

    # ── Date picker — prev & next month button ────────────────────────────────────
    date_picker_prev_month      = "//button[contains(@class,'rdrPprevButton')]"
    date_picker_next_month      = "//button[contains(@class,'rdrNextButton')]"

    # ── Date picker — select a specific day ──────────────────────────────────────
    date_picker_day             = "//button[contains(@class,'rdrDay')]//span[@class='rdrDayNumber']/span[normalize-space(text())='%s']"

    # ── Export button ─────────────────────────────────────────────────────────────
    btn_export                  = "//button[.//span[normalize-space(text())='Export']]"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_course_booking_time      = "//th[normalize-space(text())='Course & Booking Time']"
    th_player_name              = "//th[normalize-space(text())='Player Name']"
    th_bays                     = "//th[normalize-space(text())='Bays']"
    th_balls                    = "//th[normalize-space(text())='Balls']"
    th_rentals_addons           = "//th[normalize-space(text())='Rentals & Add-ons']"
    th_amount                   = "//th[normalize-space(text())='Amount']"
    th_booking_status           = "//th[normalize-space(text())='Booking status']"

    # ── Table — all rows ──────────────────────────────────────────────────────────
    tbl_all_rows                = "//tbody/tr"

    # ── Table — row by player name ────────────────────────────────────────────────
    tbl_row_by_player           = "//td[normalize-space(text())='%s']/ancestor::tr[1]"

    # ── Table — row by course + date ─────────────────────────────────────────────
    tbl_row_by_course_date      = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/ancestor::tr[1]"

    # ── Column 1 — course name ────────────────────────────────────────────────────
    tbl_col_course_name         = "//td[normalize-space(text())='%s']/preceding-sibling::td[1]//p[@class='font-bold' and normalize-space(text())='%s']"

    # ── Column 1 — booking date ───────────────────────────────────────────────────
    tbl_col_booking_date        = "//td[normalize-space(text())='%s']/preceding-sibling::td[1]//p[normalize-space(text())='%s']"

    # ── Column 1 — booking time ───────────────────────────────────────────────────
    tbl_col_booking_time        = "//td[normalize-space(text())='%s']/preceding-sibling::td[1]//span[normalize-space(text())='%s']"

    # ── Column 1 — booking channel ───────────────────────────────────────────────
    tbl_col_booking_channel     = "//td[normalize-space(text())='%s']/preceding-sibling::td[1]//p[normalize-space(text())='ONLINE']"

    # ── Column 2 — player name ────────────────────────────────────────────────────
    tbl_col_player_name         = "//td[normalize-space(text())='%s']"

    # ── Column 3 — bays ───────────────────────────────────────────────────────────
    tbl_col_bays                = "//td[normalize-space(text())='%s']/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 4 — balls ──────────────────────────────────────────────────────────
    tbl_col_balls               = "//td[normalize-space(text())='%s']/following-sibling::td[2][normalize-space(text())='%s']"

    # ── Column 4 — balls time based ──────────────────────────────────────────────
    tbl_col_balls_time_based    = "//td[normalize-space(text())='%s']/following-sibling::td[2]//i[normalize-space(text())='time based']"

    # ── Column 5 — rentals & add-ons (no rentals) ────────────────────────────────
    tbl_col_no_rentals          = "//td[normalize-space(text())='%s']/following-sibling::td[3][normalize-space(text())='-']"

    # ── Column 5 — rentals & add-ons (has rentals) ───────────────────────────────
    tbl_col_rentals             = "//td[normalize-space(text())='%s']/following-sibling::td[3]/div[contains(normalize-space(text()),'%s')]"

    # ── Column 5 — rental item list ──────────────────────────────────────────────
    tbl_col_rental_item         = "//td[normalize-space(text())='%s']/following-sibling::td[3]//ul/li[normalize-space(text())='%s']"

    # ── Column 6 — amount ─────────────────────────────────────────────────────────
    tbl_col_amount              = "//td[normalize-space(text())='%s']/following-sibling::td[4][normalize-space(text())='%s']"

    # ── Column 7 — booking status badge ──────────────────────────────────────────
    tbl_col_status              = "//td[normalize-space(text())='%s']/following-sibling::td[5]//span[normalize-space(text())='%s']"

    # ── Pagination — previous button ─────────────────────────────────────────────
    pagination_prev             = "//li[contains(@class,'previous')]/a"

    # ── Pagination — next button ──────────────────────────────────────────────────
    pagination_next             = "//li[contains(@class,'next')]/a"

    # ── Pagination — active page ──────────────────────────────────────────────────
    pagination_active           = "//li[contains(@class,'active')]/a"

    # ── Pagination — next page (following-sibling of active) ─────────────────────
    pagination_next_of_active   = "//li[contains(@class,'active')]/following-sibling::li[1]/a"

    # ── Pagination — previous page (preceding-sibling of active) ─────────────────
    pagination_prev_of_active   = "//li[contains(@class,'active')]/preceding-sibling::li[1]/a"

    # ── Pagination — specific page number ────────────────────────────────────────
    pagination_page_number      = "//li/a[normalize-space(text())='%s']"

    # ── Pagination — items per page input ────────────────────────────────────────
    pagination_per_page_input   = "//input[@type='number' and @min='1' and @max='500']"

    # ── Pagination — each pages label ────────────────────────────────────────────
    pagination_per_page_label   = "//span[normalize-space(text())='each pages']"
    
    # ── Table headers ─────────────────────────────────────────────────────────────
    th_driving_range_cancellation_time = "//th[normalize-space(text())='Driving range & cancellation time']"
    th_cancelled_by                    = "//th[normalize-space(text())='Cancelled by']"
    th_refund_amount                   = "//th[normalize-space(text())='Refund amount']"
    th_refund_status                   = "//th[normalize-space(text())='Refund status']"

    # ── Column 3 — cancelled by ───────────────────────────────────────────────────
    tbl_col_cancelled_by               = "//td[normalize-space(text())='%s']/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 4 — refund amount ──────────────────────────────────────────────────
    tbl_col_refund_amount              = "//td[normalize-space(text())='%s']/following-sibling::td[2][normalize-space(text())='%s']"

    # ── Column 5 — refund status (no refund) ─────────────────────────────────────
    tbl_col_refund_status_none         = "//td[normalize-space(text())='%s']/following-sibling::td[3]//div[normalize-space(text())='-']"

    # ── Column 5 — refund status PENDING ─────────────────────────────────────────
    tbl_col_refund_status_pending      = "//td[normalize-space(text())='%s']/following-sibling::td[3]//div[normalize-space(text())='PENDING']"

    # ── Column 5 — refund status dynamic ─────────────────────────────────────────
    tbl_col_refund_status              = "//td[normalize-space(text())='%s']/following-sibling::td[3]//div[normalize-space(text())='%s']"
    
    # ── Table headers ─────────────────────────────────────────────────────────────
    th_driving_range_reschedule_time   = "//th[normalize-space(text())='Driving range & reschedule time']"
    th_rescheduled_by                  = "//th[normalize-space(text())='Rescheduled by']"
    th_reschedule_fee                  = "//th[normalize-space(text())='Reschedule fee']"

    # ── Column 3 — rescheduled by ─────────────────────────────────────────────────
    tbl_col_rescheduled_by             = "//td[normalize-space(text())='%s']/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 4 — reschedule fee ─────────────────────────────────────────────────
    tbl_col_reschedule_fee             = "//td[normalize-space(text())='%s']/following-sibling::td[2][normalize-space(text())='%s']"
    
    # ── Page title ────────────────────────────────────────────────────────────────
    tee_time_page_title             = "//p[normalize-space(text())='TeeTime Bookings']"

    # ── Search input ──────────────────────────────────────────────────────────────
    tee_time_search_input           = "//input[@placeholder='Find player or booking ID' and @name='keyword']"

    # ── Status dropdown ───────────────────────────────────────────────────────────
    tee_time_status_select          = "//select[@name='status']"
    tee_time_status_option          = "//select[@name='status']/option[normalize-space(text())='%s']"

    # ── Golf course react-select ──────────────────────────────────────────────────
    tee_time_course_select_input    = "//input[@id='react-select-3-input']"
    tee_time_course_select_hidden   = "//input[@name='golf_course_ids']"
    tee_time_course_placeholder     = "//div[@id='react-select-3-placeholder' and normalize-space(text())='Select...']"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_course_booking_time_tt       = "//th[normalize-space(text())='Course & booking time']"
    th_no_of_players                = "//th[normalize-space(text())='No. of Players']"
    th_payment_link                 = "//th[normalize-space(text())='Payment link']"

    # ── Column 1 — session type (DAY_SESSION / NIGHT_SESSION) ────────────────────
    tbl_col_session_type            = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]//span[normalize-space(text())='%s']"

    # ── Column 2 — number of players ─────────────────────────────────────────────
    tbl_col_no_of_players           = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 3 — amount ─────────────────────────────────────────────────────────
    tbl_col_amount_tt               = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/following-sibling::td[2][normalize-space(text())='%s']"

    # ── Column 4 — payment link ───────────────────────────────────────────────────
    tbl_col_payment_link            = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/following-sibling::td[3]"

    # ── Column 5 — booking status badge ──────────────────────────────────────────
    tbl_col_status_tt               = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/following-sibling::td[4]//span[normalize-space(text())='%s']"

    # ── Status badge variants ─────────────────────────────────────────────────────
    tbl_col_status_upcoming_tt      = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/following-sibling::td[4]//span[normalize-space(text())='UPCOMING']"
    tbl_col_status_finished_tt      = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/following-sibling::td[4]//span[normalize-space(text())='FINISHED']"
    tbl_col_status_expired_tt       = "//td[.//p[normalize-space(text())='%s'] and .//p[normalize-space(text())='%s']]/following-sibling::td[4]//span[normalize-space(text())='EXPIRED']"
    
    
    # ── Modal ─────────────────────────────────────────────────────────────────────
    modal_title                     = "//h3[normalize-space(text())='Online Booking Details']"
    modal_close_btn                 = "//div[contains(@class,'justify-between') and .//h3[normalize-space(text())='Online Booking Details']]//img[not(contains(@class,'opacity-0'))]"

    # ── Booking Summary section ───────────────────────────────────────────────────
    modal_booking_summary_title     = "//h5[normalize-space(text())='Booking Summary']"
    modal_booking_number            = "//h5[contains(normalize-space(text()),'Booking #%s')]"
    modal_booking_status_badge      = "//h5[normalize-space(text())='Booking Summary']/ancestor::div[1]/following-sibling::div//span[normalize-space(text())='%s']"

    modal_golf_course               = "//p[normalize-space(text())='Golf Course']/following-sibling::span[normalize-space(text())='%s']"
    modal_date                      = "//p[normalize-space(text())='Date']/following-sibling::span[normalize-space(text())='%s']"
    modal_times                     = "//p[normalize-space(text())='Times']/following-sibling::span[normalize-space(text())='%s']"
    modal_bays                      = "//p[normalize-space(text())='Bays']/following-sibling::div[normalize-space(text())='%s']"
    modal_bay_type                  = "//p[normalize-space(text())='Bay type']/following-sibling::div[normalize-space(text())='%s']"

    # ── Player info ───────────────────────────────────────────────────────────────
    modal_player_name               = "//p[normalize-space(text())='Player name']/following-sibling::span[normalize-space(text())='%s']"
    modal_phone_number              = "//p[normalize-space(text())='Phone number']/following-sibling::span[normalize-space(text())='%s']"
    modal_email                     = "//p[normalize-space(text())='Email']/following-sibling::div[normalize-space(text())='%s']"

    # ── Items section ─────────────────────────────────────────────────────────────
    modal_items_title               = "//h5[normalize-space(text())='Items']"
    modal_item_name                 = "//h5[normalize-space(text())='Items']/ancestor::div[1]/following-sibling::hr/following-sibling::div//span[1][normalize-space(text())='%s']"
    modal_item_price                = "//h5[normalize-space(text())='Items']/ancestor::div[1]/following-sibling::hr/following-sibling::div//span[2][normalize-space(text())='%s']"

    # ── Notes section ─────────────────────────────────────────────────────────────
    modal_notes_title               = "//h5[normalize-space(text())='Notes']"

    # ── Assigned bays section ─────────────────────────────────────────────────────
    modal_assigned_bays_title       = "//h5[normalize-space(text())='Assigned bays']"
    modal_assigned_bay_time         = "//h5[normalize-space(text())='Assigned bays']/ancestor::div[1]/following-sibling::hr/following-sibling::div//p[normalize-space(text())='%s']"
    modal_assigned_bay_list         = "//h5[normalize-space(text())='Assigned bays']/ancestor::div[1]/following-sibling::hr/following-sibling::div//p[normalize-space(text())='%s']/following-sibling::span[normalize-space(text())='%s']"

    # ── Payment summary section ───────────────────────────────────────────────────
    modal_payment_summary_title     = "//h5[normalize-space(text())='Payment summary']"
    modal_payment_status_badge      = "//h5[normalize-space(text())='Payment summary']/ancestor::div[1]/following-sibling::div//span[normalize-space(text())='%s']"
    modal_subtotal                  = "//p[normalize-space(text())='Subtotal']/following-sibling::span[normalize-space(text())='%s']"
    modal_total                     = "//p[normalize-space(text())='Total']/following-sibling::div[normalize-space(text())='%s']"
    modal_download_receipt_btn      = "//button[normalize-space(text())='Download receipt']"

    # ── Footer actions ────────────────────────────────────────────────────────────
    modal_more_actions_btn          = "//div[normalize-space(text())='More actions']"
    modal_send_email_notification   = "//a[normalize-space(text())='Send email notification']"
    modal_done_btn                  = "//button[normalize-space(text())='Done']"