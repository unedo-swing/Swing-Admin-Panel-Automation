class CreateAPromoCodeLocators:
    # ── Create new promo code header ──────────────────────────────────────────────
    create_promo_header_title           = "//p[normalize-space(text())='Create new promo code']"
    create_promo_header_close_btn       = "//button[.//path[contains(@d,'M6 18L18 6M6 6l12 12')]]"
    create_promo_header_save_btn        = "//button[normalize-space(text())='Save promo code']"
    
    # ── Create promo code — promo code information section ────────────────────────
    create_promo_info_title             = "//h2[normalize-space(text())='Promo code information']"
    create_promo_type_label             = "//label[contains(normalize-space(.),'Promo code type')]"
    create_promo_type_select            = "//input[@id='react-select-group_type-input']"
    create_promo_type_option            = "//div[@role='option' and @id[contains(.,'react-select-group_type')] and normalize-space(text())='%s']"
    
    # ── Promo code information — additional fields ─────────────────────────────────
    create_promo_title_label            = "//label[contains(normalize-space(.),'Title') and not(contains(normalize-space(.),'Promo code'))]"
    create_promo_title_input            = "//input[@placeholder='Promo code title (Ex: January Promo)' and @type='text']"
    create_promo_title_char_count       = "//input[@placeholder='Promo code title (Ex: January Promo)']/following-sibling::p[contains(normalize-space(text()),'/120')]"
    create_promo_code_label             = "//label[contains(normalize-space(.),'Code') and not(contains(normalize-space(.),'type')) and not(contains(normalize-space(.),'category'))]"
    create_promo_code_input             = "//input[@placeholder='Promo code (Ex: JAN50)' and @type='text']"
    create_promo_code_char_count        = "//input[@placeholder='Promo code (Ex: JAN50)']/following-sibling::p[contains(normalize-space(text()),'/50')]"
    create_promo_quantity_label         = "//label[contains(normalize-space(.),'Quantity')]"
    create_promo_quantity_input         = "//input[@placeholder='Ex: 100' and @inputmode='numeric']"
    create_promo_category_label         = "//label[normalize-space(text())='Promo code category']"
    create_promo_category_select        = "//input[@id='react-select-promo_category_id-input']"
    create_promo_category_placeholder   = "//div[@id='react-select-promo_category_id-placeholder']"
    create_promo_category_hidden        = "//input[@name='promo_category_id' and @type='hidden']"
    create_promo_category_option        = "//div[@role='option' and @id[contains(.,'react-select-promo_category_id')] and normalize-space(text())='%s']"
    create_promo_description_label      = "//span[normalize-space(text())='Description']"
    create_promo_description_textarea   = "//textarea[@placeholder='Enter description' and @name='description']"
    
    # ── Amount & Limits section ───────────────────────────────────────────────────
    create_promo_amount_limits_title    = "//h2[normalize-space(text())='Amount & Limits']"

    # ── Amount type select ────────────────────────────────────────────────────────
    create_promo_amount_type_select     = "//input[@id='react-select-type-input']"
    create_promo_amount_type_hidden     = "//input[@name='type' and @type='hidden']"
    create_promo_amount_type_option     = "//div[@role='option' and @id[contains(.,'react-select-type-option')] and normalize-space(text())='%s']"
    create_promo_amount_type_percentage = "//div[@id='react-select-type-option-0' and normalize-space(text())='Percentage (%)']"
    create_promo_amount_type_fix_value  = "//div[@id='react-select-type-option-1' and normalize-space(text())='Fix Value (Rp)']"

    # ── Percentage amount ─────────────────────────────────────────────────────────
    create_promo_percentage_label       = "//label[contains(normalize-space(.),'Percentage amount')]"
    create_promo_percentage_input       = "//input[@placeholder='Enter percentage amount' and @inputmode='numeric']"

    # ── Minimum purchase ──────────────────────────────────────────────────────────
    create_promo_min_purchase_label     = "//label[normalize-space(text())='Minimum purchase']"
    create_promo_min_purchase_desc      = "//p[normalize-space(text())='Require a minimum subtotal to qualify for discount.']"
    create_promo_min_purchase_toggle    = "//label[normalize-space(text())='Minimum purchase']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    create_promo_min_purchase_amount_label = "//label[contains(normalize-space(.),'Minimum purchase amount')]"
    create_promo_min_purchase_amount_input = "//input[@placeholder='Rp. Enter minimum purchase amount' and @inputmode='numeric']"

    # ── Maximum amount cap ────────────────────────────────────────────────────────
    create_promo_max_cap_label          = "//label[normalize-space(text())='Maximum amount cap (percentage only)']"
    create_promo_max_cap_desc           = "//p[normalize-space(text())='Set the maximum discount value per promo code usage.']"
    create_promo_max_cap_toggle         = "//label[normalize-space(text())='Maximum amount cap (percentage only)']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    create_promo_max_cap_amount_label   = "//label[contains(normalize-space(.),'Maximum cap amount')]"
    create_promo_max_cap_amount_input   = "//input[@placeholder='Rp. Enter maximum cap amount' and @inputmode='numeric']"

    # ── Maximum usage ─────────────────────────────────────────────────────────────
    create_promo_max_usage_label        = "//label[normalize-space(text())='Maximum usage']"
    create_promo_max_usage_desc         = "//p[normalize-space(text())='Set a limit on how many times a user can use this promo.']"
    create_promo_max_usage_toggle       = "//label[normalize-space(text())='Maximum usage']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    create_promo_max_usage_count_label  = "//label[contains(normalize-space(.),'Maximum usage count')]"
    create_promo_max_usage_count_input  = "//input[@placeholder='Ex: 1' and @inputmode='numeric']"

    # ── Quota limit ───────────────────────────────────────────────────────────────
    create_promo_quota_limit_toggle_label = "//label[normalize-space(text())='Quota limit']"
    create_promo_quota_limit_desc       = "//p[normalize-space(text())='Limits how many times promo code can be applied throughout all players.']"
    create_promo_quota_limit_toggle     = "//label[normalize-space(text())='Quota limit']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    create_promo_quota_limit_input      = "//input[@placeholder='Ex: 100' and @inputmode='numeric']"
    
    # ── Fix value amount (create promo) ──────────────────────────────────────────
    create_promo_fix_value_label        = "//label[contains(normalize-space(.),'Fix value amount')]"
    create_promo_fix_value_input        = "//input[@placeholder='Fix value amount' and @inputmode='numeric']"
    create_promo_fix_value_error        = "//p[normalize-space(text())='Amount value must be at least 1']"
    
    # ── Eligibility section ───────────────────────────────────────────────────────
    create_promo_eligibility_title      = "//h2[normalize-space(text())='Eligibility']"

    # ── Specific golf course toggle ───────────────────────────────────────────────
    create_promo_specific_gc_label      = "//p[normalize-space(text())='Eligible on specific golf course']"
    create_promo_specific_gc_desc       = "//p[normalize-space(text())='Promo code can only be used on specific golf course']"
    create_promo_specific_gc_toggle     = "//p[normalize-space(text())='Eligible on specific golf course']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"

    # ── Select golf courses ───────────────────────────────────────────────────────
    create_promo_select_gc_label        = "//label[normalize-space(text())='Select golf courses']"
    create_promo_select_all_courses     = "//input[@id='select-all-courses']"
    create_promo_select_all_courses_label = "//label[@for='select-all-courses']"
    create_promo_course_checkbox        = "//label[text() = '%s']/preceding-sibling::input" ## //label[text() = 'Imperial Klub Golf']/preceding-sibling::input
    create_promo_bay_checkbox           = "//label[text() = '%s']/parent::div//following-sibling::div[1]//label[text() = '%s']/preceding-sibling::input" ## //label[text() = 'Imperial Klub Golf']/parent::div//following-sibling::div[1]//label[text() = 'Regular']/preceding-sibling::input

    # ── Schedule validity ─────────────────────────────────────────────────────────
    create_promo_schedule_validity_label = "//p[normalize-space(text())='Schedule validity']"
    create_promo_schedule_validity_desc = "//p[normalize-space(text())='Select how long the promo code is going to be able to be used by players after redeemed.']"
    create_promo_schedule_type_select   = "//input[@id='react-select-schedule_type-input']"
    create_promo_schedule_type_hidden   = "//input[@name='schedule_type' and @type='hidden']"
    create_promo_schedule_type_option   = "//div[@role='option' and @id[contains(.,'react-select-schedule_type')] and normalize-space(text())='%s']"
    create_promo_schedule_date_range    = "//div[@id='react-select-schedule_type-option-0']"
    create_promo_schedule_duration      = "//div[@id='react-select-schedule_type-option-1']"

    # ── Date range ────────────────────────────────────────────────────────────────
    create_promo_date_range_label       = "//label[normalize-space(text())='Date range ']"
    create_promo_start_date_input       = "//span[normalize-space(text())='Start date']/following-sibling::div//input[@placeholder='DD / MM / YYYY']"
    create_promo_end_date_input         = "//span[normalize-space(text())='End date']/following-sibling::div//input[@placeholder='DD / MM / YYYY']"

    # ── Time validity ─────────────────────────────────────────────────────────────
    create_promo_time_validity_label    = "//p[normalize-space(text())='Time validity']"
    create_promo_time_validity_desc     = "//p[normalize-space(text())='Promo code can only be used in a specific time frame.']"
    create_promo_time_validity_toggle   = "//p[normalize-space(text())='Time validity']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"
    create_promo_start_time_hh          = "(//span[normalize-space(text())='Start Time']/following-sibling::div//input[@placeholder='HH'])[1]"
    create_promo_start_time_mm          = "(//span[normalize-space(text())='Start Time']/following-sibling::div//input[@placeholder='MM'])[1]"
    create_promo_end_time_hh            = "(//span[normalize-space(text())='End Time']/following-sibling::div//input[@placeholder='HH'])[1]"
    create_promo_end_time_mm            = "(//span[normalize-space(text())='End Time']/following-sibling::div//input[@placeholder='MM'])[1]"

    # ── Day validity ──────────────────────────────────────────────────────────────
    create_promo_day_validity_label     = "//p[normalize-space(text())='Day Validity']"
    create_promo_day_validity_desc      = "//p[normalize-space(text())='Promo code can only be used in specific days.']"
    create_promo_day_validity_toggle    = "//p[normalize-space(text())='Day Validity']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"
    create_promo_repeats_on_label       = "//label[normalize-space(text())='Repeats on...']"
    create_promo_day_sunday             = "//input[@id='day-0' and @value='0']"
    create_promo_day_monday             = "//input[@id='day-1' and @value='1']"
    create_promo_day_tuesday            = "//input[@id='day-2' and @value='2']"
    create_promo_day_wednesday          = "//input[@id='day-3' and @value='3']"
    create_promo_day_thursday           = "//input[@id='day-4' and @value='4']"
    create_promo_day_friday             = "//input[@id='day-5' and @value='5']"
    create_promo_day_saturday           = "//input[@id='day-6' and @value='6']"
    create_promo_day_by_value           = "//input[@id='day-%s']"
    create_promo_day_label              = "//label[normalize-space() = '%s']/preceding-sibling::input"

    # ── Latest time from booking validity ────────────────────────────────────────
    create_promo_booking_validity_label = "//p[normalize-space(text())='Latest time from booking validity']"
    create_promo_booking_validity_desc  = "//p[normalize-space(text())='When enabled, you can specify the latest that a promo code can be applied from the booking time.']"
    create_promo_booking_validity_toggle = "//p[normalize-space(text())='Latest time from booking validity']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"
    create_promo_booking_validity_days_label = "//span[normalize-space(text())='Promo code can only be used at least']"
    create_promo_booking_validity_days_input = "//input[@placeholder='0' and @inputmode='numeric']"
    
    # ── Day validity — Public Holiday (tee time promo eligibility) ────────────────
    create_promo_day_public_holiday     = "//input[@id='day-7' and @value='7']"
    create_promo_day_public_holiday_label = "//label[@for='day-7' and normalize-space(text())='Public Holiday']"
    
    # ── Schedule validity — Duration after redeemed ───────────────────────────────
    create_promo_duration_label         = "//label[normalize-space(text())='Duration']"
    create_promo_duration_val_label     = "//label[contains(normalize-space(.),'Val')]"
    create_promo_duration_val_input     = "//label[contains(normalize-space(.),'Val')]/following-sibling::div//input[@placeholder='0' and @inputmode='numeric']"
    create_promo_duration_unit_label    = "//label[contains(normalize-space(.),'Unit')]"
    create_promo_duration_unit_select   = "//input[@id='react-select-duration_unit-input']"
    create_promo_duration_unit_hidden   = "//input[@name='duration_unit' and @type='hidden']"
    create_promo_duration_unit_option   = "//div[@role='option' and @id[contains(.,'react-select-duration_unit')] and normalize-space(text())='%s']"
    
    # ── Tournament eligibility (create promo — tournament type) ───────────────────
    create_promo_specific_tournament_label  = "//p[normalize-space(text())='Apply on specific tournaments']"
    create_promo_specific_tournament_desc   = "//p[normalize-space(text())='Promo code can only be used on specific tournaments.']"
    create_promo_specific_tournament_toggle = "//p[normalize-space(text())='Apply on specific tournaments']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"

    # ── Select tournaments ────────────────────────────────────────────────────────
    create_promo_select_tournaments_label       = "//label[normalize-space(text())='Select tournaments']"
    create_promo_select_all_tournaments_checkbox = "//input[@id='select-all-tournaments']"
    create_promo_select_all_tournaments_label   = "//label[@for='select-all-tournaments']"
    create_promo_tournament_checkbox_by_name    = "//label[normalize-space(text())='%s' and contains(@class,'cursor-pointer text-sm text-gray-700')]/preceding-sibling::input[@type='checkbox']"

    # ── Apply on specific player ──────────────────────────────────────────────────
    create_promo_specific_player_label      = "//p[normalize-space(text())='Apply on specific player']"
    create_promo_specific_player_desc       = "//p[normalize-space(text())='Promo code can only be used by a specific player.']"
    create_promo_specific_player_toggle     = "//p[normalize-space(text())='Apply on specific player']/ancestor::div[contains(@class,'flex-1')]/following-sibling::div//input[@type='checkbox']"
    create_promo_player_select              = "//input[@id='react-select-specific_player-input']"
    create_promo_player_hidden              = "//input[@name='specific_player' and @type='hidden']"
    create_promo_player_option              = "//div[@role='option' and @id[contains(.,'react-select-specific_player')] and contains(normalize-space(.),'%s')]"
    
    
    # ── Campaign association section ──────────────────────────────────────────────
    create_promo_campaign_title         = "//h2[normalize-space(text())='Campaign association']"
    create_promo_campaign_label         = "//label[normalize-space(text())='Campaign']"
    create_promo_campaign_select        = "//input[@id='react-select-campaign-input']"
    create_promo_campaign_placeholder   = "//div[@id='react-select-campaign-placeholder']"
    create_promo_campaign_hidden        = "//input[@name='campaign' and @type='hidden']"

    # ── Cofunding ─────────────────────────────────────────────────────────────────
    create_promo_cofunding_label        = "//span[normalize-space(text())='Cofunding']"
    create_promo_cofunding_desc         = "//p[normalize-space(text())='Determine the portion of the promotion borne by Swing and Partners.']"
    create_promo_cofunding_toggle       = "//span[normalize-space(text())='Cofunding']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Cofunding percentage inputs ───────────────────────────────────────────────
    create_promo_swing_percentage_label = "//label[normalize-space(text())='Percentage covered by Swing']"
    create_promo_swing_percentage_input = "//label[normalize-space(text())='Percentage covered by Swing']/following-sibling::div//input[@placeholder='100']"
    create_promo_partner_percentage_label = "//label[normalize-space(text())='Percentage covered by Partners']"
    create_promo_partner_percentage_input = "//label[normalize-space(text())='Percentage covered by Partners']/following-sibling::div//input[@placeholder='0']"
    
    
    # --- New BX GET Y
    create_promo_amount_buy_x_get_y_input = "(//span[text() = 'BXGY type']/parent::div/following-sibling::div//input)[1]"
    create_promo_amount_buy_x_get_y_label = "//span[text() = 'BXGY type']"
    create_promo_bxgy_tag_label = "//label[normalize-space() = 'BXGY tag']"
    create_promo_bxgy_tag_input = "//label[normalize-space() = 'BXGY tag']/following-sibling::div//input"
    create_promo_bxgy_conditions_title = "//h3[normalize-space() = 'BXGY Conditions']"
    create_promo_add_another_bxgy_condition_button = "//button[text() = '+ Add another BXGY condition']"
    create_promo_bxgy_if_buy_input_index = "(//span[normalize-space() = 'If buy']/following-sibling::div[1]//input)[%s]"
    create_promo_bxgy_then_get_input_index = "(//span[normalize-space() = 'Then get']/following-sibling::div[1]//input)[%s]"
    create_promo_bxgy_limit_at_input_index = "(//span[normalize-space() = 'Limit at']/following-sibling::div[1]//input)[%s]"
    create_promo_bxgy_delete_button = "(//h3[normalize-space() = 'BXGY Conditions']/following-sibling::div//button)[%s]"
    
    