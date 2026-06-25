class SwingPassLocators:
    menu_plan_settings = "//div[text() = 'Plan settings']"
    menu_subscribe_member = "//div[text() = 'Subscribed members']"
    
    #bulk inject tab
    tab_bulk_inject = "//*[text() = 'Bulk Inject']"
    button_add_row = "//button[contains(text(), 'Add Row')]"
    button_clear_row = "//button[text() = 'Clear All']"
    input_qty_row = "//button[text() = 'Add']/preceding-sibling::input"
    button_add_qty_row = "//button[text() = 'Add']"
    input_player_name = "//th[text() = '#']/ancestor::thead/following-sibling::tbody/tr[%s]/td[2]/input"
    div_player_name = "//div[contains(@id,'dropdown')]" # coba dulu
    input_durations = "//th[text() = '#']/ancestor::thead/following-sibling::tbody/tr[%s]/td[3]/input"
    input_full_name = "//th[text() = '#']/ancestor::thead/following-sibling::tbody/tr[%s]/td[4]/input"
    input_photo = "//th[text() = '#']/ancestor::thead/following-sibling::tbody/tr[%s]/td[5]/input[@type='file']"
    input_notes = "//th[text() = '#']/ancestor::thead/following-sibling::tbody/tr[%s]/td[6]/input"
    button_delete_row = "//th[text() = '#']/ancestor::thead/following-sibling::tbody/tr[%s]/td[7]/button"
    button_submit_bullk_inject = "//button[contains(text(), 'Submit Bulk Inject')]"
    error_message_active_subscription = "//th[text() = '#']/ancestor::thead/following-sibling::tbody/tr[%s]//p[text() = 'Player already has an active subscription']"
    
    #batch Result 
    title_batch_result = "//p[text() = 'Batch Result']"
    total_bulk_inject = "//p[text() = 'Total']/following-sibling::p"
    total_succeed_inject = "//p[text() = 'Succeeded']/following-sibling::p"
    total_failed_inject = "//p[text() = 'Failed']/following-sibling::p"
    status_batch_restul = "//p[text() = 'Failed']/following-sibling::p"
    tab_table_all = "//button[contains(text(), 'All')]"
    tab_table_success = "//button[contains(text(), 'Success')]"
    tab_table_failed = "//button[contains(text(), 'Failed')]"
    
    
    # ── Plan settings sidebar menu ────────────────────────────────────────────────
    plan_menu_plan_settings             = "//li[.//div[normalize-space(text())='Plan settings']]"
    plan_menu_exclusive_promo_codes     = "//li[.//div[normalize-space(text())='Exclusive promo codes']]"
    plan_menu_subscribed_members        = "//li[.//div[normalize-space(text())='Subscribed members']]"
    plan_menu_swing_pass_promo_codes    = "//li[.//div[normalize-space(text())='Swing Pass promo codes']]"
    plan_menu_subscription_history      = "//li[.//div[normalize-space(text())='Subscription History']]"
    plan_menu_payment_links             = "//li[.//div[normalize-space(text())='Payment links']]"

    # ── Active menu item ──────────────────────────────────────────────────────────
    plan_menu_active                    = "//li[contains(@class,'bg-[#F2F2F5]')]//div[contains(@class,'text-[#5C00E6]')]"
    
    # ── Plan settings section ─────────────────────────────────────────────────────
    plan_settings_title                 = "//p[normalize-space(text())='Plan settings']"
    plan_settings_subtitle              = "//p[normalize-space(text())='Set the available plans for Swing Pass. You can set the plan duration, price, and whether it\\'s mandatory or not.']"

    # ── Available plans section ───────────────────────────────────────────────────
    available_plans_title               = "//p[normalize-space(text())='Available plans']"

    # ── Plan row — by duration label ──────────────────────────────────────────────
    plan_row_by_duration                = "//div[contains(@class,'rounded-t-lg') and .//div[normalize-space(text())='%s']]"

    # ── Plan row — set as most popular radio ──────────────────────────────────────
    plan_set_most_popular_radio         = "//div[normalize-space(text())='%s']/following-sibling::div//input[@type='radio']"
    plan_set_most_popular_label         = "//div[normalize-space(text())='%s']/following-sibling::div//p[normalize-space(text())='Set as most popular']"

    # ── Plan row — remove plan ────────────────────────────────────────────────────
    plan_remove_btn                     = "//div[normalize-space(text())='%s']/following-sibling::div//p[normalize-space(text())='Remove plan']"

    # ── Plan row — move up/down ───────────────────────────────────────────────────
    plan_move_up_btn                    = "//div[normalize-space(text())='%s']/following-sibling::div//img[@alt='move up']"
    plan_move_down_btn                  = "//div[normalize-space(text())='%s']/following-sibling::div//img[@alt='move down']"

    # ── Plan duration input ───────────────────────────────────────────────────────
    plan_duration_label                 = "//label[normalize-space(text())='Plan duration']"
    plan_duration_input                 = "//input[@placeholder='Enter plan duration' and @type='text']"
    plan_duration_input_nth             = "(//input[@placeholder='Enter plan duration' and @type='text'])[%s]"

    # ── Base price input ──────────────────────────────────────────────────────────
    plan_base_price_label               = "//label[normalize-space(text())='Base price']"
    plan_base_price_input               = "//input[@placeholder='Enter Base price' and @type='text']"
    plan_base_price_input_nth           = "(//input[@placeholder='Enter Base price' and @type='text'])[%s]"

    # ── Enable discounted price toggle ────────────────────────────────────────────
    plan_enable_discount_label          = "//label[normalize-space(text())='Enable discounted price']"
    plan_enable_discount_desc           = "//p[normalize-space(text())='The base price will be crossed out and the discounted price will be used instead']"
    plan_enable_discount_toggle         = "//label[normalize-space(text())='Enable discounted price']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    plan_enable_discount_toggle_nth     = "(//label[normalize-space(text())='Enable discounted price']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox'])[%s]"

    # ── Discounted price input ────────────────────────────────────────────────────
    plan_discounted_price_label         = "//label[normalize-space(text())='Discounted price']"
    plan_discounted_price_input         = "//input[@placeholder='Enter Discounted price' and @type='text']"
    plan_discounted_price_input_nth     = "(//input[@placeholder='Enter Discounted price' and @type='text'])[%s]"

    # ── Add plan & save buttons ───────────────────────────────────────────────────
    plan_add_plan_btn                   = "//button[normalize-space(text())='Add Plan']"
    plan_discard_changes_btn            = "//button[normalize-space(text())='Discard changes']"
    plan_save_changes_btn               = "//button[normalize-space(text())='Save changes']"
    
    
    # ── Exclusive promo codes page ────────────────────────────────────────────────
    promo_codes_search_input            = "//input[@placeholder='Find exclusive promo codes..']"
    promo_codes_create_btn              = "//button[normalize-space(text())='Create new exclusive promo code']"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_promo_title                      = "//th[normalize-space(text())='Title']"
    th_promo_code                       = "//th[normalize-space(text())='Code']"
    th_promo_amount                     = "//th[normalize-space(text())='Amount']"
    th_promo_quantity                   = "//th[normalize-space(text())='Quantity']"
    th_promo_code_type                  = "//th[normalize-space(text())='Promo code type']"

    # ── Table — all rows ──────────────────────────────────────────────────────────
    promo_tbl_all_rows                  = "//tbody/tr"

    # ── Table — row by promo title ────────────────────────────────────────────────
    promo_tbl_row_by_title              = "//td[normalize-space(text())='%s']/ancestor::tr[1]"

    # ── Column 1 — title ──────────────────────────────────────────────────────────
    promo_tbl_col_title                 = "//td[normalize-space(text())='%s']"

    # ── Column 2 — code ───────────────────────────────────────────────────────────
    promo_tbl_col_code                  = "//td[normalize-space(text())='%s']/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 3 — amount ─────────────────────────────────────────────────────────
    promo_tbl_col_amount                = "//td[normalize-space(text())='%s']/following-sibling::td[2][normalize-space(text())='%s']"

    # ── Column 4 — quantity ───────────────────────────────────────────────────────
    promo_tbl_col_quantity              = "//td[normalize-space(text())='%s']/following-sibling::td[3][normalize-space(text())='%s']"

    # ── Column 5 — promo code type ────────────────────────────────────────────────
    promo_tbl_col_type                  = "//td[normalize-space(text())='%s']/following-sibling::td[4][normalize-space(text())='%s']"

    # ── Column 6 — action dropdown ───────────────────────────────────────────────
    promo_tbl_col_action_dropdown       = "//td[normalize-space(text())='%s']/following-sibling::td[5]//label"
    promo_tbl_action_edit               = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Edit promo')]"
    promo_tbl_action_delete             = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Delete promo')]"
    
    
    # ── Promo code information section ────────────────────────────────────────────
    promo_code_info_title               = "//h2[normalize-space(text())='Promo code information']"
    promo_code_type_select              = "//input[@id='react-select-group_type-input']"
    promo_code_type_hidden              = "//input[@name='group_type' and @type='hidden']"
    promo_code_type_option              = "//div[@role='option' and normalize-space(text())='%s']"
    promo_code_type_driving_range       = "//div[@role='option' and normalize-space(text())='Driving range']"
    promo_code_type_tee_time            = "//div[@role='option' and normalize-space(text())='Tee Time']"
    promo_code_type_tournament          = "//div[@role='option' and normalize-space(text())='Tournament']"

    # ── Promo code information fields ─────────────────────────────────────────────
    promo_code_info_title2              = "//h2[normalize-space(text())='Promo code Information']"
    promo_code_title_label              = "//label[contains(normalize-space(.),'Title')]"
    promo_code_title_input              = "//input[@placeholder='Promo code title (Ex: January Promo)']"
    promo_code_code_label               = "//label[contains(normalize-space(.),'Code')]"
    promo_code_code_input               = "//input[@placeholder='Promo code (Ex: JAN50)']"
    promo_code_quantity_label           = "//label[contains(normalize-space(.),'Quantity')]"
    promo_code_quantity_input           = "//input[@placeholder='Ex: 1']"
    promo_code_refresh_select           = "//input[@id='react-select-refresh_schedule-input']"
    promo_code_refresh_hidden           = "//input[@name='refresh_schedule' and @type='hidden']"
    promo_code_category_select          = "//input[@id='react-select-promo_category_id-input']"
    promo_code_description_label        = "//span[normalize-space(text())='Description']"
    promo_code_description_textarea     = "//textarea[@placeholder='Enter description' and @name='description']"

    # ── Amount section ────────────────────────────────────────────────────────────
    promo_amount_title                  = "//h2[normalize-space(text())='Amount']"
    promo_amount_type_label             = "//span[normalize-space(text())='Amount type']"
    promo_amount_type_select            = "//input[@id='react-select-type-input']"
    promo_amount_type_hidden            = "//input[@name='type' and @type='hidden']"
    promo_percentage_amount_label       = "//label[contains(normalize-space(.),'Percentage amount')]"
    promo_percentage_amount_input       = "//input[@placeholder='Enter percentage amount']"
    promo_minimum_purchase_label        = "//label[normalize-space(text())='Minimum purchase']"
    promo_minimum_purchase_toggle       = "//label[normalize-space(text())='Minimum purchase']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    promo_max_amount_cap_label          = "//label[normalize-space(text())='Maximum amount cap (percentage only)']"
    promo_max_amount_cap_toggle         = "//label[normalize-space(text())='Maximum amount cap (percentage only)']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Schedule validity section ─────────────────────────────────────────────────
    promo_schedule_validity_title       = "//h2[normalize-space(text())='Schedule validity']"
    promo_time_validity_label           = "//label[normalize-space(text())='Time validity']"
    promo_time_validity_toggle          = "//label[normalize-space(text())='Time validity']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    promo_day_validity_label            = "//label[normalize-space(text())='Day Validity']"
    promo_day_validity_toggle           = "//label[normalize-space(text())='Day Validity']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Eligibility section ───────────────────────────────────────────────────────
    promo_eligibility_title             = "//h2[normalize-space(text())='Eligibility']"
    promo_specific_dr_label             = "//label[normalize-space(text())='Apply on specific driving ranges']"
    promo_specific_dr_toggle            = "//label[normalize-space(text())='Apply on specific driving ranges']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    promo_select_dr_label               = "//span[normalize-space(text())='Select driving ranges']"
    promo_select_all_checkbox           = "//input[@id='select-all-golf-courses']"
    promo_select_all_label              = "//label[@for='select-all-golf-courses']"
    promo_dr_checkbox_by_name           = "//label[normalize-space(text())='%s']/preceding-sibling::input[@type='checkbox']"
    promo_dr_bay_checkbox_by_name       = "//label[normalize-space(text())='%s']/preceding-sibling::input[@type='checkbox']"

    # ── Payment method ────────────────────────────────────────────────────────────
    promo_payment_method_label          = "//label[contains(normalize-space(.),'Payment method')]"
    promo_payment_method_select         = "//input[@id='react-select-payment_-input']"
    
    
    # ── Fix value amount ──────────────────────────────────────────────────────────
    promo_fix_value_label               = "//label[contains(normalize-space(.),'Fix value amount')]"
    promo_fix_value_input               = "//input[@placeholder='Fix value amount' and @type='text']"
    promo_fix_value_error               = "//p[normalize-space(text())='Amount value must be a number']"
    
    # ── Minimum purchase amount ───────────────────────────────────────────────────
    promo_min_purchase_amount_label     = "//label[contains(normalize-space(.),'Minimum purchase amount')]"
    promo_min_purchase_amount_input     = "//input[@placeholder='Rp. Enter minimum purchase amount' and @type='text']"
    
    # ── Maximum amount cap ────────────────────────────────────────────────────────
    promo_max_amount_cap_amount_label   = "//label[contains(normalize-space(.),'Maximum amount cap')]"
    promo_max_amount_cap_amount_input   = "//input[@placeholder='Rp. Enter maximum amount cap' and @type='text']"
    
    
    # ── Time validity inputs ──────────────────────────────────────────────────────
    promo_time_validity_start_hh        = "(//div[contains(@class,'flex gap-3')]//input[@placeholder='HH'])[1]"
    promo_time_validity_start_mm        = "(//div[contains(@class,'flex gap-3')]//input[@placeholder='MM'])[1]"
    promo_time_validity_end_hh          = "(//div[contains(@class,'flex gap-3')]//input[@placeholder='HH'])[2]"
    promo_time_validity_end_mm          = "(//div[contains(@class,'flex gap-3')]//input[@placeholder='MM'])[2]"

    # ── Day validity — repeats on ─────────────────────────────────────────────────
    promo_repeats_on_label              = "//b[normalize-space(text())='Repeats on...']"
    promo_day_sunday                    = "//input[@type='checkbox' and @id='0' and @value='0']"
    promo_day_sunday_label              = "//label[@for='0' and normalize-space(text())='Sunday']"
    promo_day_monday                    = "//input[@type='checkbox' and @id='1' and @value='1']"
    promo_day_monday_label              = "//label[@for='1' and normalize-space(text())='Monday']"
    promo_day_tuesday                   = "//input[@type='checkbox' and @id='2' and @value='2']"
    promo_day_tuesday_label             = "//label[@for='2' and normalize-space(text())='Tuesday']"
    promo_day_wednesday                 = "//input[@type='checkbox' and @id='3' and @value='3']"
    promo_day_wednesday_label           = "//label[@for='3' and normalize-space(text())='Wednesday']"
    promo_day_thursday                  = "//input[@type='checkbox' and @id='4' and @value='4']"
    promo_day_thursday_label            = "//label[@for='4' and normalize-space(text())='Thursday']"
    promo_day_friday                    = "//input[@type='checkbox' and @id='5' and @value='5']"
    promo_day_friday_label              = "//label[@for='5' and normalize-space(text())='Friday']"
    promo_day_saturday                  = "//input[@type='checkbox' and @id='6' and @value='6']"
    promo_day_saturday_label            = "//label[@for='6' and normalize-space(text())='Saturday']"
    promo_day_by_value                  = "//input[@type='checkbox' and @value='%s']"
    
    
    # ── Eligible golf course ──────────────────────────────────────────────────────
    promo_eligible_gc_label             = "//p[normalize-space(text())='Eligible golf course']"
    promo_eligible_gc_select            = "//input[@id='react-select-7-input']"

    # ── Session validity ──────────────────────────────────────────────────────────
    promo_session_validity_label        = "//label[normalize-space(text())='Session validity']"
    promo_session_validity_desc         = "//p[normalize-space(text())='Promo code can only be used in a specific time session']"
    promo_session_validity_toggle       = "//label[normalize-space(text())='Session validity']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Session validity — valid on ───────────────────────────────────────────────
    promo_valid_on_label                = "//span[normalize-space(text())='Valid on...']"
    promo_day_session_checkbox          = "//span[normalize-space(text())='Day Session']/preceding-sibling::input[@type='checkbox']"
    promo_day_session_label             = "//span[normalize-space(text())='Day Session']"
    promo_session_slot_checkbox         = "//span[normalize-space(text())='%s']/preceding-sibling::input[@type='checkbox']"
    promo_session_slot_label            = "//span[normalize-space(text())='%s' and contains(@class,'text-xs')]"

    # ── Day validity (tee time variant) ──────────────────────────────────────────
    promo_tt_day_validity_label         = "//label[normalize-space(text())='Day validity']"
    promo_tt_day_validity_desc          = "//p[normalize-space(text())='Promo code can only be used on specific days (Ex: Saturday & Sunday only).']"
    promo_tt_day_validity_toggle        = "//label[normalize-space(text())='Day validity']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Repeats on (tee time variant with span labels) ────────────────────────────
    promo_tt_repeats_on_label           = "//span[normalize-space(text())='Repeats on...']"
    promo_tt_day_checkbox_by_name       = "//span[normalize-space(text())='%s' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_sunday                 = "//span[normalize-space(text())='Sunday' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_monday                 = "//span[normalize-space(text())='Monday' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_tuesday                = "//span[normalize-space(text())='Tuesday' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_wednesday              = "//span[normalize-space(text())='Wednesday' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_thursday               = "//span[normalize-space(text())='Thursday' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_friday                 = "//span[normalize-space(text())='Friday' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_saturday               = "//span[normalize-space(text())='Saturday' and contains(@class,'text-sm text-[#1C1C28]')]/preceding-sibling::input[@type='checkbox']"
    promo_tt_day_public_holiday         = "//span[normalize-space(text())='Public Holiday']/preceding-sibling::input[@type='checkbox']"
    
    
    # ── Tournament eligibility ────────────────────────────────────────────────────
    promo_specific_tournament_label     = "//p[normalize-space(text())='Apply on specific tournaments']"
    promo_specific_tournament_desc      = "//p[normalize-space(text())='Promo code can only be used on specific tournaments.']"
    promo_specific_tournament_toggle    = "//p[normalize-space(text())='Apply on specific tournaments']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"

    # ── Select tournaments ────────────────────────────────────────────────────────
    promo_select_tournaments_label      = "//label[normalize-space(text())='Select tournaments']"
    promo_select_all_tournaments_checkbox = "//input[@id='select-all-tournaments']"
    promo_select_all_tournaments_label  = "//label[@for='select-all-tournaments']"
    promo_tournament_checkbox_by_name   = "//label[normalize-space(text())='%s' and contains(@class,'cursor-pointer text-sm text-gray-700')]/preceding-sibling::input[@type='checkbox']"

    # ── Apply on specific player ──────────────────────────────────────────────────
    promo_specific_player_label         = "//p[normalize-space(text())='Apply on specific player']"
    promo_specific_player_desc          = "//p[normalize-space(text())='Promo code can only be used by a specific player.']"
    promo_specific_player_toggle        = "//p[normalize-space(text())='Apply on specific player']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"
    promo_player_select                 = "//input[@id='react-select-specific_player-input']"
    promo_player_hidden                 = "//input[@name='specific_player' and @type='hidden']"

    # ── Minimum player number ─────────────────────────────────────────────────────
    promo_min_player_number_label       = "//label[normalize-space(text())='Minimum player number']"
    promo_min_player_number_desc        = "//p[normalize-space(text())='Require a minimum number of players to be able to use promo code']"
    promo_min_player_number_toggle      = "//label[normalize-space(text())='Minimum player number']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    promo_min_player_number_input       = "//input[@placeholder='Enter Minimum player number' and @type='text']"
    
    
    # ── Subscribed members tabs ───────────────────────────────────────────────────
    members_tab_members                 = "//p[normalize-space(text())='Members' and contains(@class,'text-[#5C00E6]')]"
    members_tab_waiting_verification    = "//p[normalize-space(text())='Waiting for verification']"
    members_tab_unverified_resubmission = "//p[normalize-space(text())='Unverified & Waiting for Resubmission']"
    members_tab_pending_member          = "//p[normalize-space(text())='Pending Member']"
    members_tab_inject_member           = "//p[normalize-space(text())='Inject Member']"
    members_tab_bulk_inject             = "//p[normalize-space(text())='Bulk Inject']"
    members_tab_renew_injected          = "//p[normalize-space(text())='Renew Injected']"
    members_tab_dormant                 = "//p[normalize-space(text())='Dormant']"

    # ── Active tab ────────────────────────────────────────────────────────────────
    members_tab_active                  = "//div[contains(@class,'border-[#5C00E6]')]//p[contains(@class,'text-[#5C00E6]')]"

    # ── Tab badges ────────────────────────────────────────────────────────────────
    members_tab_members_badge           = "//p[normalize-space(text())='Members']/following-sibling::div//p"
    members_tab_unverified_badge        = "//p[normalize-space(text())='Unverified & Waiting for Resubmission']/following-sibling::div//p"
    members_tab_pending_badge           = "//p[normalize-space(text())='Pending Member']/following-sibling::div//p"
    members_tab_dormant_badge           = "//p[normalize-space(text())='Dormant']/following-sibling::div//p"
    
    # ── Subscribed members search & export ────────────────────────────────────────
    members_search_input                = "//input[@placeholder='Find members..']"
    members_count_label                 = "//p[contains(normalize-space(text()),'members') and contains(@class,'text-[#8F90A6]')]"
    members_export_btn                  = "//button[.//p[normalize-space(text())='Export members']]"
    
    # ── Subscribed members table headers ──────────────────────────────────────────
    th_members_full_name                = "//th[normalize-space(text())='Full name']"
    th_members_membership_id            = "//th[normalize-space(text())='Membership ID']"
    th_members_billing_plan             = "//th[normalize-space(text())='Billing plan']"
    th_members_join_renew_date          = "//th[normalize-space(text())='Join or renew date']"
    th_members_status                   = "//th[normalize-space(text())='Status']"

    # ── Table — all rows ──────────────────────────────────────────────────────────
    members_tbl_all_rows                = "//tbody/tr"

    # ── Table — row by member name ────────────────────────────────────────────────
    members_tbl_row_by_name             = "//td[normalize-space(text())='%s']/ancestor::tr[1]"

    # ── Column 1 — full name ──────────────────────────────────────────────────────
    members_tbl_col_full_name           = "//td[normalize-space(text())='%s']"

    # ── Column 2 — membership ID ──────────────────────────────────────────────────
    members_tbl_col_membership_id       = "//td[normalize-space(text())='%s']/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 3 — billing plan ───────────────────────────────────────────────────
    members_tbl_col_billing_plan        = "//td[normalize-space(text())='%s']/following-sibling::td[2][normalize-space(text())='%s']"

    # ── Column 4 — join or renew date ─────────────────────────────────────────────
    members_tbl_col_join_date           = "//td[normalize-space(text())='%s']/following-sibling::td[3][normalize-space(text())='%s']"

    # ── Column 5 — status badge ───────────────────────────────────────────────────
    members_tbl_col_status              = "//td[normalize-space(text())='%s']/following-sibling::td[4]//div[normalize-space(text())='%s']"
    members_tbl_col_status_active       = "//td[normalize-space(text())='%s']/following-sibling::td[4]//div[normalize-space(text())='ACTIVE']"
    members_tbl_col_status_pending      = "//td[normalize-space(text())='%s']/following-sibling::td[4]//div[normalize-space(text())='PENDING']"
    
    
    # ── Empty state ───────────────────────────────────────────────────────────────
    members_empty_state                 = "//p[normalize-space(text())='No data found']"
    
    # ── Verification status column header ─────────────────────────────────────────
    th_members_verification_status      = "//th[normalize-space(text())='Verification Status']"

    # ── Verification status badge values ─────────────────────────────────────────
    members_tbl_col_status_waiting_resubmission = "//td[normalize-space(text())='%s']/following-sibling::td[4]//div[normalize-space(text())='WAITING FOR RESUBMISSION']"
    
    
    # ── Pending member search & count ─────────────────────────────────────────────
    pending_member_search_input         = "//input[@placeholder='Search player...']"
    pending_member_count_label          = "//p[contains(normalize-space(text()),'pending subscription')]"

    # ── Pending member table headers ──────────────────────────────────────────────
    th_pending_player                   = "//th[normalize-space(text())='Player']"
    th_pending_plan                     = "//th[normalize-space(text())='Plan']"
    th_pending_subscribed_at            = "//th[normalize-space(text())='Subscribed at']"
    th_pending_xendit_plan              = "//th[normalize-space(text())='Xendit Plan']"
    th_pending_payment                  = "//th[normalize-space(text())='Payment']"
    th_pending_action                   = "//th[normalize-space(text())='Action']"

    # ── Table — row by email ──────────────────────────────────────────────────────
    pending_tbl_row_by_email            = "//p[normalize-space(text())='%s' and contains(@class,'text-[#8F90A6]')]/ancestor::tr[1]"

    # ── Column — player email ─────────────────────────────────────────────────────
    pending_tbl_col_email               = "//p[normalize-space(text())='%s' and contains(@class,'text-xs text-[#8F90A6]')]"

    # ── Column — plan ─────────────────────────────────────────────────────────────
    pending_tbl_col_plan                = "//p[normalize-space(text())='%s' and contains(@class,'text-xs')]/ancestor::td/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column — xendit plan badge ────────────────────────────────────────────────
    pending_tbl_col_xendit_plan         = "//p[normalize-space(text())='%s' and contains(@class,'text-xs')]/ancestor::td/following-sibling::td[3]//span"

    # ── Column — payment badge ────────────────────────────────────────────────────
    pending_tbl_col_payment             = "//p[normalize-space(text())='%s' and contains(@class,'text-xs')]/ancestor::td/following-sibling::td[4]//span"

    # ── Column — revert action button ────────────────────────────────────────────
    pending_tbl_col_revert_btn          = "//p[normalize-space(text())='%s' and contains(@class,'text-xs')]/ancestor::td/following-sibling::td[5]//button[normalize-space(text())='Revert']"
    
    # ── Inject member section ─────────────────────────────────────────────────────
    inject_member_title                 = "//p[normalize-space(text())='Inject Swing Pass Member']"
    inject_member_subtitle              = "//p[normalize-space(text())='Manually activate Swing Pass for a player. This bypasses payment flow.']"
    inject_member_player_label          = "//label[normalize-space(text())='Player *']"
    inject_member_player_input          = "//input[@placeholder='Search by name, email, or phone...']"
    inject_member_reset_btn             = "//button[normalize-space(text())='Reset']"
    inject_member_inject_btn            = "//button[normalize-space(text())='Inject Swing Pass']"
    
    
    # ── Inject member player search dropdown ──────────────────────────────────────
    inject_member_dropdown_container    = "//div[contains(@class,'absolute z-10 mt-1 max-h-48 w-full overflow-auto')]"
    inject_member_dropdown_option       = "//div[contains(@class,'absolute z-10')]//p[normalize-space(text())='%s']/ancestor::div[contains(@class,'cursor-pointer')]"
    inject_member_dropdown_option_name  = "//div[contains(@class,'absolute z-10')]//p[@class='font-medium' and normalize-space(text())='%s']"
    inject_member_dropdown_option_detail = "//div[contains(@class,'absolute z-10')]//p[@class='font-medium' and normalize-space(text())='%s']/following-sibling::p[contains(@class,'text-xs')]"
    
    # ── Inject member form — additional fields ────────────────────────────────────
    inject_member_selected_player_text  = "//p[contains(@class,'text-[#36B37E]') and contains(normalize-space(text()),'Selected:')]"
    inject_member_duration_label        = "//label[normalize-space(text())='Duration (months) *']"
    inject_member_duration_input        = "//input[@placeholder='e.g. 1, 3, 6, 12' and @type='number']"
    inject_member_full_name_label       = "//label[normalize-space(text())='Full Name (as per IC) *']"
    inject_member_full_name_input       = "//input[@placeholder='Enter name exactly as on identity card']"
    inject_member_selfie_label          = "//label[normalize-space(text())='Selfie Photo *']"
    inject_member_selfie_upload_area    = "//p[normalize-space(text())='Click to upload selfie photo']/ancestor::div[contains(@class,'cursor-pointer flex flex-col')]"
    inject_member_selfie_input          = "//input[@type='file' and @accept='image/*']"
    inject_member_notes_label           = "//label[normalize-space(text())='Notes']"
    inject_member_notes_textarea        = "//textarea[@placeholder='e.g. Cash payment received, referral from...']"
    
    
    # ── Bulk inject section ───────────────────────────────────────────────────────
    bulk_inject_title                   = "//p[normalize-space(text())='Bulk Inject Swing Pass Member']"
    bulk_inject_subtitle                = "//p[normalize-space(text())='Manually activate Swing Pass for multiple players at once.']"
    bulk_inject_row_count_label         = "//span[contains(normalize-space(text()),'rows') and contains(@class,'text-sm font-semibold')]"
    bulk_inject_add_row_btn             = "//button[normalize-space(text())='+ Add Row']"
    bulk_inject_clear_all_btn           = "//button[normalize-space(text())='Clear All']"
    bulk_inject_qty_input               = "//input[@placeholder='Qty' and @type='number']"
    bulk_inject_qty_add_btn             = "//input[@placeholder='Qty']/following-sibling::button[normalize-space(text())='Add']"
    bulk_inject_incomplete_warning      = "//p[contains(normalize-space(text()),'row(s) incomplete')]"
    bulk_inject_submit_btn              = "//button[contains(normalize-space(text()),'Submit Bulk Inject')]"

    # ── Bulk inject table headers ─────────────────────────────────────────────────
    th_bulk_row_number                  = "//thead//th[normalize-space(text())='#']"
    th_bulk_player                      = "//thead//th[normalize-space(text())='Player *']"
    th_bulk_duration                    = "//thead//th[normalize-space(text())='Duration (Months) *']"
    th_bulk_full_name                   = "//thead//th[normalize-space(text())='Full Name *']"
    th_bulk_photo                       = "//thead//th[normalize-space(text())='Photo *']"
    th_bulk_notes                       = "//thead//th[normalize-space(text())='Notes']"
    th_bulk_del                         = "//thead//th[normalize-space(text())='Del']"

    # ── Bulk inject table row inputs (by row index) ───────────────────────────────
    bulk_inject_row_player_input        = "(//input[@placeholder='Search player...'])[%s]"
    bulk_inject_row_duration_input      = "(//input[@placeholder='Months' and @type='number'])[%s]"
    bulk_inject_row_full_name_input     = "(//input[@placeholder='Full name'])[%s]"
    bulk_inject_row_photo_upload        = "(//input[@type='file' and @accept='image/*'])[%s]"
    bulk_inject_row_notes_input         = "(//input[@placeholder='Notes'])[%s]"
    bulk_inject_row_delete_btn          = "(//button[contains(@class,'text-[#FF2A12]') and .//svg])[%s]"

    # ── Batch history section ─────────────────────────────────────────────────────
    batch_history_title                 = "//p[normalize-space(text())='Batch History']"
    th_batch_name                       = "//thead//th[normalize-space(text())='Batch Name']"
    th_batch_admin                      = "//thead//th[normalize-space(text())='Admin']"
    th_batch_status                     = "//thead//th[normalize-space(text())='Status']"
    th_batch_total                      = "//thead//th[normalize-space(text())='Total']"
    th_batch_success                    = "//thead//th[normalize-space(text())='Success']"
    th_batch_failed                     = "//thead//th[normalize-space(text())='Failed']"
    th_batch_date                       = "//thead//th[normalize-space(text())='Date']"
    batch_tbl_row_by_name               = "//td[normalize-space(text())='%s']/ancestor::tr[1]"
    batch_tbl_col_status_completed      = "//td[normalize-space(text())='%s']/following-sibling::td[2]//span[normalize-space(text())='COMPLETED']"
    batch_tbl_col_status_partial        = "//td[normalize-space(text())='%s']/following-sibling::td[2]//span[normalize-space(text())='PARTIALLY_COMPLETED']"
    
    # ── Batch result page ─────────────────────────────────────────────────────────
    batch_result_back_btn               = "//button[contains(normalize-space(text()),'Back to Batch History')]"
    batch_result_title                  = "//p[normalize-space(text())='Batch Result']"
    batch_result_batch_name             = "//p[contains(@class,'text-[#8F90A6]') and contains(normalize-space(text()),'BULK-')]"

    # ── Batch result summary ──────────────────────────────────────────────────────
    batch_result_total_label            = "//p[normalize-space(text())='Total']"
    batch_result_total_value            = "//p[normalize-space(text())='Total']/following-sibling::p"
    batch_result_succeeded_label        = "//p[normalize-space(text())='Succeeded']"
    batch_result_succeeded_value        = "//p[normalize-space(text())='Succeeded']/following-sibling::p"
    batch_result_failed_label           = "//p[normalize-space(text())='Failed']"
    batch_result_failed_value           = "//p[normalize-space(text())='Failed']/following-sibling::p"
    batch_result_status_badge           = "//p[normalize-space(text())='Status']/following-sibling::span"

    # ── Batch result filter buttons ───────────────────────────────────────────────
    batch_result_filter_all             = "//button[contains(normalize-space(text()),'All (')]"
    batch_result_filter_success         = "//button[contains(normalize-space(text()),'Success (')]"
    batch_result_filter_failed          = "//button[contains(normalize-space(text()),'Failed (')]"

    # ── Batch result table headers ────────────────────────────────────────────────
    th_batch_result_player              = "//thead//th[normalize-space(text())='Player']"
    th_batch_result_email               = "//thead//th[normalize-space(text())='Email']"
    th_batch_result_duration            = "//thead//th[normalize-space(text())='Duration']"
    th_batch_result_status              = "//thead//th[normalize-space(text())='Status']"
    th_batch_result_reason              = "//thead//th[normalize-space(text())='Reason']"
    th_batch_result_membership_code     = "//thead//th[normalize-space(text())='Membership Code']"

    # ── Batch result table row by player ─────────────────────────────────────────
    batch_result_row_by_player          = "//td[normalize-space(text())='%s']/ancestor::tr[1]"
    batch_result_col_email              = "//td[normalize-space(text())='%s']/following-sibling::td[1]"
    batch_result_col_duration           = "//td[normalize-space(text())='%s']/following-sibling::td[2]"
    batch_result_col_status             = "//td[normalize-space(text())='%s']/following-sibling::td[3]//span"
    batch_result_col_reason             = "//td[normalize-space(text())='%s']/following-sibling::td[4]"
    batch_result_col_membership_code    = "//td[normalize-space(text())='%s']/following-sibling::td[5]"

    # ── New bulk inject button ────────────────────────────────────────────────────
    batch_result_new_bulk_inject_btn    = "//button[normalize-space(text())='New Bulk Inject']"
    
    # ── Renew injected section ────────────────────────────────────────────────────
    renew_injected_title                = "//p[normalize-space(text())='Renew Injected Swing Pass Member']"
    renew_injected_subtitle             = "//p[normalize-space(text())='Extend the membership duration for an existing injected Swing Pass member.']"

    # ── Player search (reuses inject_member_player_input pattern, different context)
    renew_injected_player_input         = "//p[normalize-space(text())='Renew Injected Swing Pass Member']/ancestor::div//input[@placeholder='Search by name, email, or phone...']"
    renew_injected_selected_player_text = "//p[normalize-space(text())='Renew Injected Swing Pass Member']/ancestor::div//p[contains(@class,'text-[#36B37E]') and contains(normalize-space(text()),'Selected:')]"

    # ── Current membership card ───────────────────────────────────────────────────
    renew_membership_card               = "//p[normalize-space(text())='Current Membership']/ancestor::div[contains(@class,'rounded-xl')]"
    renew_membership_status_badge       = "//p[normalize-space(text())='Current Membership']/following-sibling::div[contains(@class,'rounded-full')]"
    renew_membership_code_label         = "//p[normalize-space(text())='Membership Code']"
    renew_membership_code_value         = "//p[normalize-space(text())='Membership Code']/following-sibling::p"
    renew_membership_active_from_label  = "//p[normalize-space(text())='Active from']"
    renew_membership_active_from_value  = "//p[normalize-space(text())='Active from']/following-sibling::p"
    renew_membership_active_until_label = "//p[normalize-space(text())='Active until']"
    renew_membership_active_until_value = "//p[normalize-space(text())='Active until']/following-sibling::p"
    renew_membership_duration_label     = "//p[normalize-space(text())='Duration']"
    renew_membership_duration_value     = "//p[normalize-space(text())='Duration']/following-sibling::p"

    # ── Extend duration & notes ───────────────────────────────────────────────────
    renew_extend_duration_label         = "//label[normalize-space(text())='Extend Duration (months) *']"
    renew_extend_duration_input         = "//label[normalize-space(text())='Extend Duration (months) *']/following-sibling::input[@type='number']"
    renew_notes_label                   = "//label[normalize-space(text())='Notes *']"
    renew_notes_textarea                = "//textarea[@placeholder='e.g. Cash payment received, extended by request...']"

    # ── Action buttons ────────────────────────────────────────────────────────────
    renew_reset_btn                     = "//button[normalize-space(text())='Reset']"
    renew_submit_btn                    = "//button[normalize-space(text())='Renew Membership']"
    
    
    # ── Swing Pass promo codes page ───────────────────────────────────────────────
    swing_pass_promo_title              = "//p[normalize-space(text())='Swing Pass promo codes']"
    swing_pass_promo_subtitle           = "//p[normalize-space(text())='Promo codes that can only be used by players to get discounts when joining Swing Pass.']"
    swing_pass_promo_search_input       = "//input[@placeholder='Find Swing Pass promo codes..']"
    swing_pass_promo_create_btn         = "//button[normalize-space(text())='Create new Swing Pass promo code']"
    swing_pass_promo_empty_state        = "//p[normalize-space(text())='No Swing Pass promo code created yet...']"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_sp_promo_code                    = "//th[normalize-space(text())='Code']"
    th_sp_promo_quota                   = "//th[normalize-space(text())='Quota quantity']"
    th_sp_promo_amount                  = "//th[normalize-space(text())='Amount']"
    th_sp_promo_date_range              = "//th[normalize-space(text())='Date range validity']"
    th_sp_promo_member_type             = "//th[normalize-space(text())='Member type']"

    # ── Table — row by code ───────────────────────────────────────────────────────
    sp_promo_tbl_row_by_code            = "//td[normalize-space(text())='%s']/ancestor::tr[1]"
    sp_promo_tbl_col_code               = "//td[normalize-space(text())='%s']"
    sp_promo_tbl_col_quota              = "//td[normalize-space(text())='%s']/following-sibling::td[1][normalize-space(text())='%s']"
    sp_promo_tbl_col_amount             = "//td[normalize-space(text())='%s']/following-sibling::td[2][normalize-space(text())='%s']"
    sp_promo_tbl_col_date_range         = "//td[normalize-space(text())='%s']/following-sibling::td[3][normalize-space(text())='%s']"
    sp_promo_tbl_col_member_type        = "//td[normalize-space(text())='%s']/following-sibling::td[4][normalize-space(text())='%s']"
    sp_promo_tbl_action_dropdown        = "//td[normalize-space(text())='%s']/following-sibling::td[5]//label"
    sp_promo_tbl_action_edit            = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Edit')]"
    sp_promo_tbl_action_delete          = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Delete promo')]"
    
    
    # ── Create Swing Pass promo code modal ────────────────────────────────────────
    sp_promo_modal_title                = "//p[normalize-space(text())='Create new Swing Pass promo code']"
    sp_promo_modal_close_btn            = "//button[.//img[@alt='Close']]"

    # ── Promo code information ────────────────────────────────────────────────────
    sp_promo_code_label                 = "//label[contains(normalize-space(.),'Code') and not(contains(normalize-space(.),'promo'))]"
    sp_promo_code_input                 = "//input[@placeholder='Promo code (Ex: JAN50)']"
    sp_promo_quota_label                = "//label[contains(normalize-space(.),'Quota quantity')]"
    sp_promo_quota_input                = "//input[@placeholder='Ex: 1']"

    # ── Amount section ────────────────────────────────────────────────────────────
    sp_promo_amount_type_select         = "//select[@name='type']"
    sp_promo_amount_type_percentage     = "//select[@name='type']//option[@value='PERCENTAGE']"
    sp_promo_amount_type_fix_value      = "//select[@name='type']//option[@value='FIX_VALUE']"
    sp_promo_amount_input               = "//input[@placeholder='Enter amount' and @type='text']"
    sp_promo_max_cap_label              = "//label[normalize-space(text())='Maximum amount cap (percentage only)']"
    sp_promo_max_cap_toggle             = "//label[normalize-space(text())='Maximum amount cap (percentage only)']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Validity section ──────────────────────────────────────────────────────────
    sp_promo_validity_start_date        = "//input[@name='start' and @type='date']"
    sp_promo_validity_end_date          = "//input[@name='end' and @type='date']"

    # ── Member type checkboxes ────────────────────────────────────────────────────
    sp_promo_member_type_new_checkbox   = "//input[@id='NEW' and @type='checkbox']"
    sp_promo_member_type_new_label      = "//label[@for='NEW']"
    sp_promo_member_type_existing_checkbox = "//input[@id='EXISTING' and @type='checkbox']"
    sp_promo_member_type_existing_label = "//label[@for='EXISTING']"

    # ── Save button ───────────────────────────────────────────────────────────────
    sp_promo_save_btn                   = "//button[normalize-space(text())='Save Swing Pass promo code']"
    
    # ── SP promo max amount cap amount input ──────────────────────────────────────
    sp_promo_max_cap_amount_input       = "//label[contains(normalize-space(.),'Maximum amount cap') and not(contains(normalize-space(.),'percentage only'))]/following-sibling::div//input[@type='text']"
    
    
    # ── Subscription history page ─────────────────────────────────────────────────
    subscription_history_title          = "//p[normalize-space(text())='Subscription History']"
    subscription_history_search_input   = "//input[@placeholder='Search player...' and contains(@class,'input-sm')]"
    subscription_history_start_date     = "(//input[@type='date' and contains(@class,'input-sm')])[1]"
    subscription_history_end_date       = "(//input[@type='date' and contains(@class,'input-sm')])[2]"
    subscription_history_sort_select    = "//select[.//option[normalize-space(text())='Newest first']]"
    subscription_history_sort_newest    = "//select[.//option[normalize-space(text())='Newest first']]//option[@value='desc']"
    subscription_history_sort_oldest    = "//select[.//option[normalize-space(text())='Newest first']]//option[@value='asc']"
    subscription_history_actions_btn    = "//button[.//span[normalize-space(text())='Actions']]"
    subscription_history_reset_btn      = "//button[@title='Reset Filters']"
    subscription_history_export_btn     = "//button[@title='Export XLSX']"
    subscription_history_page_info      = "//p[contains(normalize-space(text()),'Page') and contains(normalize-space(text()),'records')]"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_sub_history_player_name          = "//th[normalize-space(text())='Player Name']"
    th_sub_history_email                = "//th[normalize-space(text())='Email']"
    th_sub_history_plan                 = "//th[normalize-space(text())='Plan']"
    th_sub_history_action               = "//th[normalize-space(text())='Action']"
    th_sub_history_created_at           = "//th[normalize-space(text())='Created At']"

    # ── Table — row by player name ────────────────────────────────────────────────
    sub_history_tbl_row_by_name         = "//td[normalize-space(text())='%s']/ancestor::tr[1]"
    sub_history_tbl_col_name            = "//td[normalize-space(text())='%s']"
    sub_history_tbl_col_email           = "//td[normalize-space(text())='%s']/following-sibling::td[1]"
    sub_history_tbl_col_plan            = "//td[normalize-space(text())='%s']/following-sibling::td[2]"
    sub_history_tbl_col_action_badge    = "//td[normalize-space(text())='%s']/following-sibling::td[3]//span"
    sub_history_tbl_col_created_at      = "//td[normalize-space(text())='%s']/following-sibling::td[4]"
    
    
