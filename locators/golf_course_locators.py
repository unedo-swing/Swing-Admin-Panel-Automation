class GolfCourseLocators:
    # ── Page title ────────────────────────────────────────────────────────────────
    golf_courses_page_title             = "//p[normalize-space(text())='Golf Courses']"

    # ── Search input ──────────────────────────────────────────────────────────────
    golf_courses_search_input           = "//input[@placeholder='Search...' and @type='text']"

    # ── Header buttons ────────────────────────────────────────────────────────────
    btn_unavailability_schedule         = "//button[contains(normalize-space(text()),'Unavailability schedule')]"
    btn_add_new_golf_course             = "//button[normalize-space(text())='Add new golf course ']"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_number                           = "//th[normalize-space(text())='#']"
    th_golf_course_name                 = "//th[normalize-space(text())='Golf course name']"
    th_url                              = "//th[normalize-space(text())='Url']"
    th_online_status                    = "//th[normalize-space(text())='Online status']"
    th_action                           = "//th[normalize-space(text())='Action']"

    # ── Table — all rows ──────────────────────────────────────────────────────────
    tbl_all_rows                        = "//tbody/tr"

    # ── Table — row by golf course name ──────────────────────────────────────────
    tbl_row_by_course                   = "//td[.//p[normalize-space(text())='%s']]/ancestor::tr[1]"

    # ── Column 1 — row number ─────────────────────────────────────────────────────
    tbl_col_row_number                  = "//td[.//p[normalize-space(text())='%s']]/preceding-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 2 — golf course name ───────────────────────────────────────────────
    tbl_col_golf_course_name            = "//td[.//p[normalize-space(text())='%s']]//p[normalize-space(text())='%s']"

    # ── Column 3 — url ────────────────────────────────────────────────────────────
    tbl_col_url                         = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 4 — online status badge ───────────────────────────────────────────
    tbl_col_online_status               = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[2]//span[normalize-space(text())='%s']"
    tbl_col_status_available            = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[2]//span[normalize-space(text())='AVAILABLE']"
    tbl_col_status_unavailable          = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[2]//span[normalize-space(text())='UNAVAILABLE']"

    # ── Column 5 — action dropdown trigger ───────────────────────────────────────
    tbl_col_action_dropdown             = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[3]//label"

    # ── Column 5 — action dropdown — modify golf course ──────────────────────────
    tbl_col_action_modify               = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[3]//div[contains(normalize-space(text()),'Modify golf course')]"

    # ── Pagination — previous button ─────────────────────────────────────────────
    pagination_prev                     = "//li[contains(@class,'previous')]/a"

    # ── Pagination — next button ──────────────────────────────────────────────────
    pagination_next                     = "//li[contains(@class,'next')]/a"

    # ── Pagination — active page ──────────────────────────────────────────────────
    pagination_active                   = "//li[contains(@class,'active')]/a"

    # ── Pagination — next page (following-sibling of active) ─────────────────────
    pagination_next_of_active           = "//li[contains(@class,'active')]/following-sibling::li[1]/a"

    # ── Pagination — previous page (preceding-sibling of active) ─────────────────
    pagination_prev_of_active           = "//li[contains(@class,'active')]/preceding-sibling::li[1]/a"

    # ── Pagination — specific page number ────────────────────────────────────────
    pagination_page_number              = "//li/a[normalize-space(text())='%s']"

    # ── Pagination — break/jump forward ──────────────────────────────────────────
    pagination_break                    = "//li[contains(@class,'break')]/a"

    # ── Pagination — items per page input ────────────────────────────────────────
    pagination_per_page_input           = "//input[@type='number' and @min='1' and @max='500']"

    # ── Pagination — each pages label ────────────────────────────────────────────
    pagination_per_page_label           = "//span[normalize-space(text())='each pages']"
    
    
    btn_see_unavailability_list         = "//p[normalize-space(text())='See unavailability list']"
    btn_set_new_unavailability          = "//p[normalize-space(text())='Set new unavailability']"
    btn_see_affected_bookings           = "//p[normalize-space(text())='See affected bookings']"
    
    # ── Modal ─────────────────────────────────────────────────────────────────────
    unavailability_list_modal_title     = "//p[normalize-space(text())='Unavailability list']"
    unavailability_list_close_btn       = "//img[@alt='close']"

    # ── Tabs ──────────────────────────────────────────────────────────────────────
    tab_driving_ranges_virtual_golfs    = "//p[normalize-space(text())='Driving ranges / Virtual golfs']"
    tab_golf_courses_tee_times          = "//p[normalize-space(text())='Golf courses / Tee times']"

    # ── Active tab ────────────────────────────────────────────────────────────────
    tab_active                          = "//p[contains(@class,'border-b-[3px]') and contains(@class,'text-[#5C00E6]')]"

    # ── Section header ────────────────────────────────────────────────────────────
    unavailability_section_finished     = "//p[normalize-space(text())='Finished']"

    # ── List item — by course name and bay type ───────────────────────────────────
    unavailability_item_by_course       = "//p[contains(normalize-space(.),'%s')]"
    unavailability_item_by_course_bay   = "//p[contains(normalize-space(.),'%s') and .//span[normalize-space(text())='(%s)']]"

    # ── List item — date range ────────────────────────────────────────────────────
    unavailability_item_date            = "//p[contains(normalize-space(.),'%s') and .//span[normalize-space(text())='(%s)']]/following-sibling::ul//li[1][contains(normalize-space(text()),'%s')]"

    # ── List item — time range ────────────────────────────────────────────────────
    unavailability_item_time            = "//p[contains(normalize-space(.),'%s') and .//span[normalize-space(text())='(%s)']]/following-sibling::ul//li[2][contains(normalize-space(text()),'%s')]"

    # ── Footer button ─────────────────────────────────────────────────────────────
    btn_set_new_unavailability_modal    = "//button[normalize-space(text())='Set new unavailability']"
    
    
    # ── Modal ─────────────────────────────────────────────────────────────────────
    set_unavailability_modal_title      = "//p[normalize-space(text())='Set new unavailability']"

    # ── Location section ──────────────────────────────────────────────────────────
    set_unavailability_location_title   = "//p[normalize-space(text())='Location']"
    set_unavailability_location_label   = "//p[normalize-space(@class) and normalize-space(text())='Location' and contains(@class,'font-semibold')]"
    set_unavailability_location_select  = "//input[@id='react-select-3-input']"
    set_unavailability_location_placeholder = "//div[@id='react-select-3-placeholder' and normalize-space(text())='Select...']"

    # ── Date & time section ───────────────────────────────────────────────────────
    set_unavailability_date_time_title  = "//p[normalize-space(text())='Date & time duration']"
    set_unavailability_date_range_label = "//p[normalize-space(text())='Unavailable date range']"
    set_unavailability_start_date       = "//input[@name='start_date' and @type='date']"
    set_unavailability_end_date         = "//input[@name='end_date' and @type='date']"

    set_unavailability_time_range_label = "//p[normalize-space(text())='Unavailable time range']"
    set_unavailability_start_hour       = "//input[@placeholder='HH' and @value='00']"
    set_unavailability_start_minute     = "//input[@placeholder='MM' and @value='00']"
    set_unavailability_end_hour         = "//input[@placeholder='HH' and @value='23']"
    set_unavailability_end_minute       = "//input[@placeholder='MM' and @value='59']"

    # ── Time inputs by position (more specific) ───────────────────────────────────
    set_unavailability_time_start_hh    = "(//input[@placeholder='HH'])[1]"
    set_unavailability_time_start_mm    = "(//input[@placeholder='MM'])[1]"
    set_unavailability_time_end_hh      = "(//input[@placeholder='HH'])[2]"
    set_unavailability_time_end_mm      = "(//input[@placeholder='MM'])[2]"

    # ── Message section ───────────────────────────────────────────────────────────
    set_unavailability_message_title    = "//p[normalize-space(text())='Message']"
    set_unavailability_message_label    = "//label[normalize-space(text())='Unavailability message']"
    set_unavailability_message_textarea = "//textarea[@name='message' and @placeholder='Enter unavailability message']"

    # ── Footer buttons ────────────────────────────────────────────────────────────
    btn_cancel_unavailability           = "//button[normalize-space(text())='Cancel']"
    btn_save_unavailability             = "//button[normalize-space(text())='Save unvailability']"
    btn_save_unavailability_disabled    = "//button[@disabled and normalize-space(text())='Save unvailability']"
    
    
    # ── Sidebar navigation ────────────────────────────────────────────────────────
    sidebar_golf_course_profile         = "//button[normalize-space(text())='Golf course profile']"
    sidebar_golf_course_profile_active  = "//button[contains(@class,'text-[#5C00E6]') and normalize-space(text())='Golf course profile']"

    # ── Driving range parent menu ─────────────────────────────────────────────────
    sidebar_driving_range_menu          = "//button[.//span[normalize-space(text())='Driving range']]"
    sidebar_driving_range_menu_span     = "//button[.//span[normalize-space(text())='Driving range']]//span[normalize-space(text())='Driving range']"

    # ── Driving range chevron icon (expanded/collapsed) ───────────────────────────
    sidebar_driving_range_chevron       = "//button[.//span[normalize-space(text())='Driving range']]//svg"

    # ── Driving range sub-menu items ──────────────────────────────────────────────
    sidebar_driving_range_photos        = "//button[normalize-space(text())='Driving range photos']"
    sidebar_driving_range_settings      = "//button[normalize-space(text())='Driving range settings']"
    sidebar_rentals_addons              = "//button[normalize-space(text())='Rentals & add-ons']"

    # ── Sub-menu items (following-sibling from parent menu) ──────────────────────
    sidebar_driving_range_photos_sibling    = "//button[.//span[normalize-space(text())='Driving range']]/following-sibling::div//button[normalize-space(text())='Driving range photos']"
    sidebar_driving_range_settings_sibling = "//button[.//span[normalize-space(text())='Driving range']]/following-sibling::div//button[normalize-space(text())='Driving range settings']"
    sidebar_rentals_addons_sibling          = "//button[.//span[normalize-space(text())='Driving range']]/following-sibling::div//button[normalize-space(text())='Rentals & add-ons']"


    # ── Page title ────────────────────────────────────────────────────────────────
    gc_profile_title                    = "//p[normalize-space(text())='Golf course profile']"

    # ── Golf course name input ────────────────────────────────────────────────────
    gc_profile_name_label               = "//label[.//span[contains(normalize-space(text()),'Golf course name')]]"
    gc_profile_name_input               = "//input[@name='name' and @placeholder='Enter golf course name']"

    # ── Driving range service toggle ──────────────────────────────────────────────
    gc_profile_driving_range_label      = "//p[normalize-space(text())='Driving range service']"
    gc_profile_driving_range_desc       = "//p[normalize-space(text())='Course offers driving range booking via Swing']"
    gc_profile_driving_range_toggle     = "//input[@id='gc-profile-toggle-driving-range' and @name='isDrivingRange']"

    # ── Show driving range on app toggle ─────────────────────────────────────────
    gc_profile_show_driving_range_label = "//p[normalize-space(text())='Show driving range on app']"
    gc_profile_show_driving_range_desc  = "//p[normalize-space(text())='When enabled, driving range will be available for booking on the app']"
    gc_profile_show_driving_range_toggle = "//input[@id='gc-profile-toggle-show-driving-range' and @name='show_driving_range']"

    # ── Tee time service toggle ───────────────────────────────────────────────────
    gc_profile_tee_time_label           = "//p[normalize-space(text())='Tee time service']"
    gc_profile_tee_time_desc            = "//p[normalize-space(text())='Course offers tee time booking via Swing']"
    gc_profile_tee_time_toggle          = "//input[@id='gc-profile-toggle-tee-time' and @name='isTeeTime']"

    # ── Show golf course on app toggle ────────────────────────────────────────────
    gc_profile_show_tee_time_label      = "//p[normalize-space(text())='Show golf course on app']"
    gc_profile_show_tee_time_desc       = "//p[normalize-space(text())='When enabled, golf course will be available for booking on the app']"
    gc_profile_show_tee_time_toggle     = "//input[@id='gc-profile-toggle-show-tee-time' and @name='show_tee_time']"

    # ── Virtual tag toggle ────────────────────────────────────────────────────────
    gc_profile_virtual_tag_label        = "//p[normalize-space(text())=' Virtual tag']"
    gc_profile_virtual_tag_desc         = "//p[contains(normalize-space(text()),'If course is a virtual experience')]"
    gc_profile_virtual_tag_toggle       = "//input[@id='gc-profile-toggle-virtual-tag' and @name='isVirtualTag']"

    # ── Timezone select ───────────────────────────────────────────────────────────
    gc_profile_timezone_label           = "//p[normalize-space(text())='Timezone']"
    gc_profile_timezone_select          = "//select[@name='timezone']"
    gc_profile_timezone_option          = "//select[@name='timezone']/option[normalize-space(text())='%s']"

    # ── Location & Address ────────────────────────────────────────────────────────
    gc_profile_location_label           = "//p[.//span[contains(normalize-space(text()),'Location')] or contains(normalize-space(text()),'Location & Address')]"
    gc_profile_location_value           = "//p[normalize-space(text())='No location']"
    gc_profile_add_location_btn         = "//button[normalize-space(text())='Add location']"
    
    
    
    # ── Modal ─────────────────────────────────────────────────────────────────────
    edit_location_modal_title           = "//p[normalize-space(text())='Edit location']"
    edit_location_close_btn             = "//p[normalize-space(text())='Edit location']/preceding-sibling::span"

    # ── Map search input ──────────────────────────────────────────────────────────
    edit_location_search_input          = "//input[@id='headlessui-combobox-input-:r8:' and @role='combobox']"
    
    # ── Search dropdown option ────────────────────────────────────────────────────
    edit_location_search_option         = "//div[@role='option' and normalize-space(text())='%s']"

    # ── Map container ─────────────────────────────────────────────────────────────
    edit_location_map_container         = "//div[contains(@class,'gm-style')]"

    # ── Map type controls ─────────────────────────────────────────────────────────
    edit_location_map_btn_peta          = "//button[@aria-label='Tunjukkan peta jalan']"
    edit_location_map_btn_satelit       = "//button[@aria-label='Tunjukkan citra satelit']"
    edit_location_map_fullscreen_btn    = "//button[@aria-label='Beralih ke tampilan layar penuh']"

    # ── Location pin marker ───────────────────────────────────────────────────────
    edit_location_pin_marker            = "//div[contains(@class,'transXY') and contains(@class,'z-40') and contains(@class,'rounded-full') and contains(@class,'bg-[#5C00E6]') and not(contains(@class,'opacity'))]"

    # ── Footer buttons ────────────────────────────────────────────────────────────
    edit_location_cancel_btn            = "//button[normalize-space(text())='Cancel' and contains(@class,'btn-gray-purple')]"
    edit_location_confirm_btn           = "//button[normalize-space(text())='Confirm location pin']"
    edit_location_confirm_btn_disabled  = "//button[@disabled and normalize-space(text())='Confirm location pin']"
    
    
    # ── Street ────────────────────────────────────────────────────────────────────
    location_street_label               = "//label[normalize-space(text())='Street']"
    location_street_input               = "//input[@placeholder='Enter street name here' and @type='text']"

    # ── City ──────────────────────────────────────────────────────────────────────
    location_city_label                 = "//p[normalize-space(text())='City']"
    location_city_select                = "//input[@id='react-select-3-input']"
    
    # ── React select dropdown option ──────────────────────────────────────────────
    location_select_option              = "//div[@role='option' and normalize-space(text())='%s']"

    # ── State ─────────────────────────────────────────────────────────────────────
    location_state_label                = "//p[normalize-space(text())='State']"
    location_state_select               = "//input[@id='react-select-4-input']"
    location_state_select_disabled      = "//input[@id='react-select-4-input' and @disabled]"

    # ── Zip Code ──────────────────────────────────────────────────────────────────
    location_zip_code_label             = "//label[normalize-space(text())='Zip Code']"
    location_zip_code_input             = "//input[@placeholder='00000' and @type='text']"

    # ── Country ───────────────────────────────────────────────────────────────────
    location_country_label              = "//p[normalize-space(text())='Country']"
    location_country_select             = "//input[@id='react-select-5-input']"
    location_country_select_disabled    = "//input[@id='react-select-5-input' and @disabled]"
    location_country_value              = "//div[contains(@class,'css-olqui2-singleValue') and normalize-space(text())='%s']"
    
    # ── Footer buttons ────────────────────────────────────────────────────────────
    location_previous_btn               = "//button[normalize-space(text())='Previous']"
    location_finish_save_btn            = "//button[normalize-space(text())='Finish and save location']"
    
    
    # ── Online status section ─────────────────────────────────────────────────────
    online_status_title                 = "//p[normalize-space(text())='Online status']"
    online_status_label                 = "//p[normalize-space(text())='Online status' and contains(@class,'font-semibold')]"
    online_status_select                = "//input[@id='react-select-2-input']"
    online_status_selected_value        = "//div[contains(@class,'css-1dimb5e-singleValue') and normalize-space(text())='%s']"
    online_status_hidden_input          = "//input[@name='status' and @type='hidden']"
    online_status_info_text             = "//p[contains(normalize-space(text()),'Players will be able to make online booking on the Swing app.')]"
    
    # ── Online status dropdown option ─────────────────────────────────────────────
    online_status_option                = "//div[@role='option' and normalize-space(text())='%s']"
    
    # ── Root accounts section ─────────────────────────────────────────────────────
    root_accounts_title                 = "//p[normalize-space(text())='Root accounts']"
    root_accounts_empty_text            = "//p[normalize-space(text())='Root account empty (required)']"
    root_accounts_add_btn               = "//button[normalize-space(text())='+ Add another root account']"
    
    # ── Root account form ─────────────────────────────────────────────────────────
    root_account_full_name_label        = "//p[normalize-space(text())='Full name']"
    root_account_first_name_input       = "//input[@name='first_name' and @type='text']"
    root_account_last_name_input        = "//input[@name='last_name' and @type='text']"

    # ── Email ─────────────────────────────────────────────────────────────────────
    root_account_email_label            = "//label[normalize-space(text())='Email']"
    root_account_email_input            = "//input[@name='email' and @type='text']"

    # ── Password ──────────────────────────────────────────────────────────────────
    root_account_password_label         = "//label[normalize-space(text())='Password']"
    root_account_password_input         = "//input[@name='password' and @type='password']"
    root_account_password_toggle        = "//input[@name='password']/following-sibling::p"

    # ── Delete root account ───────────────────────────────────────────────────────
    root_account_delete_btn             = "//div[@id='gc-profile-btn-delete-root-account-0']"
    root_account_delete_text            = "//div[@id='gc-profile-btn-delete-root-account-0']//p[normalize-space(text())='Delete root account']"

    # ── Dynamic index (for multiple root accounts) ────────────────────────────────
    root_account_delete_btn_by_index    = "//div[@id='gc-profile-btn-delete-root-account-%s']"
    
    # ── About driving range section ───────────────────────────────────────────────
    about_dr_title                      = "//p[normalize-space(text())='About driving range']"
    about_dr_subtitle                   = "//p[normalize-space(text())='Include a short description about the driving range']"
    about_dr_label                      = "//label[normalize-space(text())='About golf course']"
    about_dr_editor                     = "//div[contains(@class,'ql-editor')]"
    about_dr_placeholder                = "//div[@data-placeholder='Enter description about golf course']"

    # ── Quill toolbar buttons ─────────────────────────────────────────────────────
    about_dr_toolbar_bold               = "//button[contains(@class,'ql-bold')]"
    about_dr_toolbar_italic             = "//button[contains(@class,'ql-italic')]"
    about_dr_toolbar_underline          = "//button[contains(@class,'ql-underline')]"
    about_dr_toolbar_link               = "//button[contains(@class,'ql-link')]"
    about_dr_toolbar_ordered_list       = "//button[contains(@class,'ql-list') and @value='ordered']"
    about_dr_toolbar_bullet_list        = "//button[contains(@class,'ql-list') and @value='bullet']"
    about_dr_toolbar_clean              = "//button[contains(@class,'ql-clean')]"
    about_dr_toolbar_header_picker      = "//span[contains(@class,'ql-header') and contains(@class,'ql-picker')]"

    # ── Driving range photos section ──────────────────────────────────────────────
    dr_photos_title                     = "//p[normalize-space(text())='Driving range Photos']"
    dr_photos_subtitle                  = "//p[normalize-space(text())='Upload up to 10 photos to showcase your course. Each image with size up to 5MB.']"

    # ── Cover photo ───────────────────────────────────────────────────────────────
    dr_cover_photo_title                = "//p[normalize-space(text())='Cover photo']"
    dr_cover_photo_desc                 = "//p[normalize-space(text())=\"Your cover photo is a player's first impression of your driving range.\"]"
    dr_cover_photo_change_btn           = "//label[@for='cover' and normalize-space(text())='Change photos']"
    dr_cover_photo_input                = "//input[@type='file' and @id='cover']"

    # ── All photos section ────────────────────────────────────────────────────────
    dr_all_photos_title                 = "//p[normalize-space(text())='All photos']"
    dr_all_photos_desc                  = "//p[normalize-space(text())='Upload the rest of the photos to really showcase your driving range.']"

    # ── Photo upload slots by index (0-8) ─────────────────────────────────────────
    dr_photo_upload_label               = "//label[@for='%s']"
    dr_photo_upload_input               = "//input[@type='file' and @id='%s']"
    dr_photo_upload_text                = "//label[@for='%s']//p[normalize-space(text())='Upload photo']"

    # ── Driving range keywords section ───────────────────────────────────────────
    dr_keywords_title                   = "//p[normalize-space(text())='Driving range keywords']"
    dr_keywords_subtitle                = "//p[normalize-space(text())='Include multiple keywords for this driving range to make it easier for players to search']"
    dr_keywords_input                   = "//input[@type='text' and @placeholder='Press enter to add tags']"
    dr_keywords_tags_list               = "//ul[@id='tags']"
    
    
    # ── Bay settings section ──────────────────────────────────────────────────────
    bay_settings_title                  = "//p[normalize-space(text())='Bay settings']"
    bay_settings_subtitle               = "//p[normalize-space(text())='Select if driving range has single or multiple types of bays.']"
    bay_settings_label                  = "//p[normalize-space(text())='Bay settings' and contains(@class,'font-semibold')]"
    bay_settings_select                 = "//input[@id='react-select-9-input']"
    bay_settings_selected_value         = "//input[@id='react-select-9-input']/ancestor::div[contains(@class,'css-hlgwow')]//div[contains(@class,'singleValue') and normalize-space(text())='%s']"
    
    # ── Bay settings dropdown option ──────────────────────────────────────────────
    bay_settings_option                 = "//div[@role='option' and normalize-space(text())='%s']"
    bay_settings_option_single          = "//div[@role='option' and normalize-space(text())='Single']"
    bay_settings_option_multiple        = "//div[@role='option' and normalize-space(text())='Multiple']"

    # ── Bay profile section ───────────────────────────────────────────────────────
    bay_profile_title                   = "//p[normalize-space(text())='Bay Profile']"
    bay_profile_enable_label            = "//p[normalize-space(text())='Enable bay profile']"
    bay_profile_enable_desc             = "//p[normalize-space(text())='When enabled, players can learn more about the bay through descriptions and pictures']"
    bay_profile_toggle                  = "//input[@type='checkbox' and @name='enableByProfile']"

    # ── Driving range time & slots section ───────────────────────────────────────
    dr_time_slots_title                 = "//p[normalize-space(text())='Driving range time & slots']"
    dr_operational_time_label           = "//label[contains(normalize-space(text()),'Operational time')]"
    dr_operational_time_start           = "//input[@name='operational_time_start' and @type='time']"
    dr_operational_time_end             = "//input[@name='operational_time_end' and @type='time']"
    dr_operational_time_info            = "//p[contains(normalize-space(text()),'Driving range operates for 6 hours in a day')]"
    dr_time_interval_label              = "//label[contains(.,'Time interval')]"
    dr_time_interval_input              = "//input[@name='time_interval' and @type='text']"
    dr_number_of_bays_label             = "//label[contains(.,'Number of bays')]"
    dr_number_of_bays_input             = "//input[@name='number_of_bay' and @type='number']"

    # ── Driving range published rate section ──────────────────────────────────────
    dr_published_rate_title             = "//p[normalize-space(text())='Driving range published rate']"
    dr_pricing_type_label               = "//p[contains(.,'Pricing type')]"
    dr_pricing_type_select              = "//input[@id='react-select-10-input']"
    dr_pricing_type_selected_value      = "//input[@id='react-select-10-input']/ancestor::div[contains(@class,'css-hlgwow')]//div[contains(@class,'singleValue') and normalize-space(text())='%s']"
    dr_pricing_type_info                = "//p[contains(normalize-space(text()),'Pricing will be determined based on ball amount purchased by players')]"
    dr_enable_pricing_schemes_label     = "//p[normalize-space(text())='Enable pricing schemes']"
    dr_enable_pricing_schemes_desc      = "//p[contains(normalize-space(text()),'Pricing can be the different depending on different days')]"
    dr_enable_pricing_schemes_toggle    = "//p[normalize-space(text())='Enable pricing schemes']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Ball set ──────────────────────────────────────────────────────────────────
    dr_ball_set_label                   = "//label[contains(normalize-space(text()),'Ball set')]"
    dr_ball_set_add_btn                 = "//p[normalize-space(text())='Add another ball set']"
    dr_minimum_ball_amount_label        = "//label[contains(.,'Minimum ball amount')]"
    dr_minimum_ball_amount_input        = "//input[@name='minimum_ball_amount' and @type='number']"
    dr_maximum_ball_amount_label        = "//label[normalize-space(text())='Maximum ball amount']"
    dr_maximum_ball_amount_input        = "//input[@name='maximum_ball_amount' and @type='number']"
    dr_ball_amount_info                 = "//p[contains(normalize-space(text()),'Minimum amount is for each time slot selected by players')]"

    # ── Advanced settings section ─────────────────────────────────────────────────
    advanced_settings_title             = "//p[normalize-space(text())='Advanced settings']"
    advanced_bay_limit_label            = "//p[normalize-space(text())='Bay limit']"
    advanced_bay_limit_desc             = "//p[normalize-space(text())='Set the maximum number of bays a player can select with a booking']"
    advanced_bay_limit_toggle           = "//p[normalize-space(text())='Bay limit']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    advanced_earliest_booking_label     = "//p[normalize-space(text())='Earliest booking time']"
    advanced_earliest_booking_desc      = "//p[normalize-space(text())='When toggled on, you can set when the earliest time available is for player to book']"
    advanced_earliest_booking_toggle    = "//p[normalize-space(text())='Earliest booking time']/ancestor::div[contains(@class,'flex')]//input[@type='checkbox']"
    advanced_booking_limit_label        = "//p[normalize-space(text())='Number of bookings limit']"
    advanced_booking_limit_desc         = "//p[normalize-space(text())='Set the maximum number of bookings a player can make per day for this bay type.']"
    advanced_booking_limit_toggle       = "//p[normalize-space(text())='Number of bookings limit']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    advanced_agree_terms_label          = "//p[normalize-space(text())='Agree terms & conditions checkbox']"
    advanced_agree_terms_desc           = "//p[normalize-space(text())='Players have to manually tick the terms & conditions checkbox to be able to book.']"
    advanced_agree_terms_toggle         = "//p[normalize-space(text())='Agree terms & conditions checkbox']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Driving range terms & conditions section ──────────────────────────────────
    dr_terms_title                      = "//p[normalize-space(text())='Driving range terms & conditions']"
    dr_terms_subtitle                   = "//p[normalize-space(text())='Include terms & conditions for players to read when they confirm their bookings.']"
    dr_terms_label                      = "//label[normalize-space(text())='Terms & conditions']"
    dr_terms_editor                     = "//div[@data-placeholder='Enter organizer information']"

    # ── Post-payment disclaimer section ───────────────────────────────────────────
    dr_post_payment_title               = "//p[normalize-space(text())='Post-payment disclaimer']"
    dr_post_payment_desc                = "//p[normalize-space(text())='Show a different disclaimer after user has made payment on the driving range']"
    dr_post_payment_toggle              = "//p[normalize-space(text())='Post-payment disclaimer']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Cancellations & reschedules section ───────────────────────────────────────
    dr_cancel_reschedule_title          = "//p[normalize-space(text())='Cancellations & reschedules']"
    dr_cancel_reschedule_subtitle       = "//p[normalize-space(text())='Allow how players are allowed to reschedule and cancel for this driving range / bay type']"

    # ── Allow cancellation ────────────────────────────────────────────────────────
    dr_allow_cancellation_label         = "//p[normalize-space(text())='Allow cancellation']"
    dr_allow_cancellation_desc          = "//p[normalize-space(text())='When toggled on, players can cancel bookings at this driving range or bay type']"
    dr_allow_cancellation_toggle        = "//input[@name='allow_cancellation' and @type='checkbox']"
    dr_refund_percentage_input          = "//input[@name='refund_percentage' and @type='number']"
    dr_promo_code_select                = "//input[@id='react-select-11-input']"
    dr_promo_code_selected_value        = "//input[@id='react-select-11-input']/ancestor::div[contains(@class,'css-hlgwow')]//div[contains(@class,'singleValue') and normalize-space(text())='%s']"
    dr_add_cancellation_condition_btn   = "//p[normalize-space(text())='Add another cancellation condition']"

    # ── Allow reschedule ──────────────────────────────────────────────────────────
    dr_allow_reschedule_label           = "//p[normalize-space(text())='Allow reschedule']"
    dr_allow_reschedule_desc            = "//p[normalize-space(text())='When toggled on, players can reschedule bookings at this driving range or bay type']"
    dr_allow_reschedule_toggle          = "//input[@name='allow_reschedule' and @type='checkbox']"
    dr_reschedule_status_select         = "//input[@id='react-select-12-input']"
    dr_reschedule_status_selected_value = "//input[@id='react-select-12-input']/ancestor::div[contains(@class,'css-hlgwow')]//div[contains(@class,'singleValue') and normalize-space(text())='%s']"
    dr_reschedule_charge_label          = "//label[normalize-space(text())='.... and charge']"
    dr_reschedule_charge_input          = "//input[@name='charge_fee' and @type='number']"
    dr_add_reschedule_condition_btn     = "//p[normalize-space(text())='Add another reschedule condition']"
    
    
    # ── Bay descriptions editor ───────────────────────────────────────────────────
    bay_profile_description_label       = "//label[normalize-space(text())='Bay descriptions']"
    bay_profile_description_editor      = "//div[@data-placeholder='Enter bay description here']"

    # ── Bay photos section ────────────────────────────────────────────────────────
    bay_profile_photos_title            = "//p[normalize-space(text())='Bay photos']"

    # ── Bay photo upload slots by index (0-8) ─────────────────────────────────────
    bay_profile_photo_upload_label      = "//label[@for='bayProfilePhoto%s']"
    bay_profile_photo_upload_input      = "//input[@type='file' and @id='bayProfilePhoto%s']"
    bay_profile_photo_upload_text       = "//label[@for='bayProfilePhoto%s']//p[normalize-space(text())='Upload photo']"
    
    # ── Pricing scheme tab / dropdown ─────────────────────────────────────────────
    pricing_scheme_tab_dropdown         = "//label[.//span[normalize-space(text())='New pricing scheme']]"
    pricing_scheme_tab_active           = "//li[contains(@class,'bg-primary')]//span[contains(@class,'font-semibold')]"
    pricing_scheme_tab_days_badge       = "//label[.//span[normalize-space(text())='New pricing scheme']]//span[contains(@class,'text-gray-500')]"
    pricing_scheme_add_new_btn          = "//button[normalize-space(text())='+ Add new pricing scheme']"

    # ── Pricing scheme name ───────────────────────────────────────────────────────
    pricing_scheme_name_label           = "//label[normalize-space(text())='Pricing scheme name']"
    pricing_scheme_name_input           = "//input[@name='name' and @type='text']"
    pricing_scheme_remove_btn           = "//p[normalize-space(text())='Remove pricing scheme']"

    # ── Time range active ─────────────────────────────────────────────────────────
    pricing_scheme_time_range_label     = "//label[normalize-space(text())='Time range active']"
    pricing_scheme_time_start           = "//input[@name='time_start' and @type='time']"
    pricing_scheme_time_end             = "//input[@name='time_end' and @type='time']"

    # ── Days active ───────────────────────────────────────────────────────────────
    pricing_scheme_days_label           = "//label[normalize-space(text())='Days active']"
    pricing_scheme_day_monday           = "//input[@type='checkbox' and @value='MONDAY']"
    pricing_scheme_day_tuesday          = "//input[@type='checkbox' and @value='TUESDAY']"
    pricing_scheme_day_wednesday        = "//input[@type='checkbox' and @value='WEDNESDAY']"
    pricing_scheme_day_thursday         = "//input[@type='checkbox' and @value='THURSDAY']"
    pricing_scheme_day_friday           = "//input[@type='checkbox' and @value='FRIDAY']"
    pricing_scheme_day_saturday         = "//input[@type='checkbox' and @value='SATURDAY']"
    pricing_scheme_day_sunday           = "//input[@type='checkbox' and @value='SUNDAY']"
    pricing_scheme_day_by_value         = "//input[@type='checkbox' and @value='%s']"
    pricing_scheme_day_label_by_text    = "//input[@type='checkbox' and @value='%s']/following-sibling::p[normalize-space(text())='%s']"
    
    
    # ── Ball set row ──────────────────────────────────────────────────────────────
    ball_set_title_value_input          = "//input[@name='title_value' and @type='number']"
    ball_set_amount_input               = "//input[@name='amount' and @type='number']"
    ball_set_delete_btn                 = "//input[@name='title_value']/ancestor::div[contains(@class,'flex justify-start')]//div[contains(@class,'cursor-pointer self-center')]"
    ball_set_add_btn                    = "//p[normalize-space(text())='Add another ball set']"
    
    
    # ── Pricing type dropdown options ─────────────────────────────────────────────
    pricing_type_option                 = "//div[@role='option' and normalize-space(text())='%s']"
    pricing_type_option_ball_based      = "//div[@role='option' and normalize-space(text())='Ball-based']"
    pricing_type_option_time_based      = "//div[@role='option' and normalize-space(text())='Time based']"
    
    
    # ── Time based rate row ───────────────────────────────────────────────────────
    time_based_minutes_display          = "//div[contains(@class,'flex justify-start')]//p[contains(normalize-space(text()),'minutes')]"
    time_based_amount_input             = "//input[@name='amount' and @type='text']"
    time_based_delete_btn               = "//input[@name='amount']/ancestor::div[contains(@class,'flex justify-start')]//div[contains(@class,'cursor-pointer self-center')]"
    time_based_add_btn                  = "//p[contains(normalize-space(text()),'Add another time set')]"
    
    
    # ── Bay limit value input ─────────────────────────────────────────────────────
    advanced_bay_limit_value_input      = "//input[@name='bay_limit_value' and @type='number']"
    advanced_bay_limit_info             = "//p[contains(normalize-space(text()),'Players can only select maximum')]"

    # ── Earliest booking time — days before input ─────────────────────────────────
    advanced_earliest_booking_label_input = "//label[contains(normalize-space(text()),'Players must book at least')]"
    advanced_earliest_booking_days_input  = "//label[contains(normalize-space(text()),'Players must book at least')]/following-sibling::div//input[@type='number']"
    advanced_earliest_booking_days_before = "//p[normalize-space(text())='days before']"

    # ── Number of bookings limit value input ──────────────────────────────────────
    advanced_booking_limit_value_label  = "//label[contains(.,'Number of bookings limit')]"
    advanced_booking_limit_value_input  = "//input[@name='number_of_bay' and @type='number']"
    
    
    # ── Post-payment disclaimer textarea ─────────────────────────────────────────
    dr_post_payment_disclaimer_label    = "//p[normalize-space(text())='Disclaimer']"
    dr_post_payment_disclaimer_textarea = "//textarea[@placeholder='Enter disclaimer message...']"
    
    
    # ── Reschedule status dropdown options ────────────────────────────────────────
    reschedule_status_option            = "//div[@role='option' and normalize-space(text())='%s']"
    reschedule_status_option_allowed    = "//div[@role='option' and normalize-space(text())='Allowed']"
    reschedule_status_option_not_allowed = "//div[@role='option' and normalize-space(text())='Not allowed']"
    
    
    # ── Cancellation condition row ────────────────────────────────────────────────
    cancel_condition_duration_input     = "//label[normalize-space(text())='If cancel ...']/following-sibling::div//input[@name='duration']"
    cancel_condition_duration_unit_btn  = "//label[normalize-space(text())='If cancel ...']/following-sibling::div//div[@role='button']"
    cancel_condition_duration_minutes   = "//label[normalize-space(text())='If cancel ...']/following-sibling::div//ul//a[normalize-space(text())='Minutes']"
    cancel_condition_duration_days      = "//label[normalize-space(text())='If cancel ...']/following-sibling::div//ul//a[normalize-space(text())='Days']"
    cancel_condition_refund_input       = "//label[normalize-space(text())='... before booking, refund ...']/following-sibling::div//input[@name='refund_percentage']"
    cancel_condition_promo_select       = "//input[@id='react-select-14-input']"
    cancel_condition_delete_btn         = "//label[normalize-space(text())='If cancel ...']/ancestor::div[contains(@class,'grid')]//div[contains(@class,'absolute right-')]"

    # ── Reschedule condition row ───────────────────────────────────────────────────
    reschedule_condition_duration_input = "//label[normalize-space(text())='If reschedule...']/following-sibling::div//input[@name='duration']"
    reschedule_condition_duration_btn   = "//label[normalize-space(text())='If reschedule...']/following-sibling::div//div[@role='button']"
    reschedule_condition_duration_minutes = "//label[normalize-space(text())='If reschedule...']/following-sibling::div//ul//a[normalize-space(text())='Minutes']"
    reschedule_condition_duration_days  = "//label[normalize-space(text())='If reschedule...']/following-sibling::div//ul//a[normalize-space(text())='Days']"
    reschedule_condition_status_select  = "//input[@id='react-select-13-input']"
    reschedule_condition_charge_input   = "//label[normalize-space(text())='If reschedule...']/ancestor::div[contains(@class,'grid')]//input[@name='charge_fee']"
    reschedule_condition_delete_btn     = "//label[normalize-space(text())='If reschedule...']/ancestor::div[contains(@class,'grid')]//div[contains(@class,'absolute right-')]"
    
    
    # ── Rentals & add-ons section ─────────────────────────────────────────────────
    rentals_addons_title                = "//p[normalize-space(text())='Rentals & add-ons']"
    rentals_addons_subtitle             = "//p[normalize-space(text())='Optional additional items for players to include in their bookings.']"
    rentals_addons_list_label           = "//p[normalize-space(text())='Rentals & add-ons item list']"

    # ── Rentals & add-ons row ─────────────────────────────────────────────────────
    rentals_addons_name_input           = "//input[@name='name' and contains(@class,'bg-[#F2F2F5]')]"
    rentals_addons_amount_input         = "//input[@name='amount' and @type='number' and contains(@class,'bg-[#F2F2F5]')]"
    rentals_addons_delete_btn           = "//input[@name='name']/ancestor::div[contains(@class,'flex justify-start')]//div[contains(@class,'cursor-pointer self-center')]"
    rentals_addons_add_btn              = "//p[normalize-space(text())='Add another rentals & add-ons']"
    
    
    # ── Tee time parent menu ──────────────────────────────────────────────────────
    sidebar_tee_time_menu               = "//button[.//span[normalize-space(text())='Tee time']]"
    sidebar_tee_time_menu_span          = "//button[.//span[normalize-space(text())='Tee time']]//span[normalize-space(text())='Tee time']"
    sidebar_tee_time_chevron            = "//button[.//span[normalize-space(text())='Tee time']]//svg"

    # ── Tee time sub-menu items ───────────────────────────────────────────────────
    sidebar_tee_time_profile            = "//button[normalize-space(text())='Tee time profile']"
    sidebar_tee_time_settings           = "//button[normalize-space(text())='Tee time settings']"

    # ── Tee time sub-menu items (following-sibling from parent menu) ──────────────
    sidebar_tee_time_profile_sibling    = "//button[.//span[normalize-space(text())='Tee time']]/following-sibling::div//button[normalize-space(text())='Tee time profile']"
    sidebar_tee_time_settings_sibling   = "//button[.//span[normalize-space(text())='Tee time']]/following-sibling::div//button[normalize-space(text())='Tee time settings']"
    
    
    # ── About tee time section ────────────────────────────────────────────────────
    about_tt_title                      = "//p[normalize-space(text())='About tee time']"
    about_tt_subtitle                   = "//p[normalize-space(text())='Include a short description about the tee time and/or the course']"
    
    
    # ── Tee time photos section ───────────────────────────────────────────────────
    tt_photos_title                     = "//p[normalize-space(text())='Tee time photos']"
    tt_photos_subtitle                  = "//p[normalize-space(text())='Upload up to 10 photos to showcase your course. Each image with size up to 5MB.']"

    # ── Cover photo ───────────────────────────────────────────────────────────────
    tt_cover_photo_label                = "//label[contains(normalize-space(text()),'Cover photo')]"
    tt_cover_photo_desc                 = "//p[normalize-space(text())='Upload a logo of the course / driving range to be displayed on the form']"
    tt_cover_photo_change_btn           = "//button[normalize-space(text())='Change photo']"
    tt_cover_photo_input                = "//input[@type='file' and @name='logoUrl' and not(@id='changePhoto')]"

    # ── All photos section ────────────────────────────────────────────────────────
    tt_all_photos_title                 = "//p[normalize-space(text())='All photos']"
    tt_all_photos_subtitle              = "//p[normalize-space(text())='Upload the rest of the photos to really showcase your tee time.']"

    # ── All photo upload slots (shared id=changePhoto) ────────────────────────────
    tt_photo_upload_inputs              = "//input[@id='changePhoto' and @type='file' and @name='logoUrl']"
    tt_photo_upload_input_nth           = "(//input[@id='changePhoto' and @type='file' and @name='logoUrl'])[%s]"
    tt_photo_upload_text_nth            = "(//input[@id='changePhoto']/following-sibling::p[normalize-space(text())='Upload photo'])[%s]"
    
    
    # ── Amenities section ─────────────────────────────────────────────────────────
    amenities_title                     = "//p[normalize-space(text())='Amenities']"
    amenities_subtitle                  = "//p[normalize-space(text())='Select the amenities and/or facilities provided by the golf course / tee time.']"

    # ── Amenities checkboxes ──────────────────────────────────────────────────────
    amenity_checkbox                    = "//span[@class='label-text' and normalize-space(text())='%s']/preceding-sibling::input[@type='checkbox']"
    amenity_accommodation               = "//span[@class='label-text' and normalize-space(text())='Accommodation']/preceding-sibling::input[@type='checkbox']"
    amenity_caddy_golf_carts            = "//span[@class='label-text' and normalize-space(text())='Caddy & golf carts']/preceding-sibling::input[@type='checkbox']"
    amenity_club_rental                 = "//span[@class='label-text' and normalize-space(text())='Club rental']/preceding-sibling::input[@type='checkbox']"
    amenity_club_valet                  = "//span[@class='label-text' and normalize-space(text())='Club valet']/preceding-sibling::input[@type='checkbox']"
    amenity_golf_lessons                = "//span[@class='label-text' and normalize-space(text())='Golf lessons']/preceding-sibling::input[@type='checkbox']"
    amenity_health_club                 = "//span[@class='label-text' and normalize-space(text())='Health club']/preceding-sibling::input[@type='checkbox']"
    amenity_locker_room                 = "//span[@class='label-text' and normalize-space(text())='Locker room']/preceding-sibling::input[@type='checkbox']"
    amenity_night_golf                  = "//span[@class='label-text' and normalize-space(text())='Night golf']/preceding-sibling::input[@type='checkbox']"
    amenity_pro_shop                    = "//span[@class='label-text' and normalize-space(text())='Pro shop']/preceding-sibling::input[@type='checkbox']"
    amenity_restaurant_dining           = "//span[@class='label-text' and normalize-space(text())='Restaurant & dining']/preceding-sibling::input[@type='checkbox']"
    amenity_shoe_rental                 = "//span[@class='label-text' and normalize-space(text())='Shoe rental']/preceding-sibling::input[@type='checkbox']"
    amenity_spa_massage                 = "//span[@class='label-text' and normalize-space(text())='Spa & massage']/preceding-sibling::input[@type='checkbox']"
    
    
    # ── More information section ──────────────────────────────────────────────────
    more_info_title                     = "//p[normalize-space(text())='More information']"
    more_info_subtitle                  = "//p[normalize-space(text())='Enter more information about the course to be shown to the players.']"
    more_info_number_of_holes_label     = "//p[normalize-space(text())='Number of holes']"
    more_info_number_of_holes_input     = "//input[@name='number_of_holes' and @type='text']"
    more_info_par_label                 = "//p[normalize-space(text())='Par']"
    more_info_par_input                 = "//input[@name='par' and @type='number']"
    more_info_length_label              = "//p[normalize-space(text())='Length (in metres)']"
    more_info_length_input              = "//input[@name='length_in_meter' and @type='number']"
    more_info_established_year_label    = "//p[normalize-space(text())='Established year']"
    more_info_established_year_input    = "//input[@name='established_year' and @type='text']"
    more_info_course_type_label         = "//p[normalize-space(text())='Course type']"
    more_info_course_type_input         = "//input[@name='course_type' and @type='text']"
    more_info_grass_type_label          = "//p[normalize-space(text())='Grass type']"
    more_info_grass_type_input          = "//input[@name='grass_type' and @type='text']"
    more_info_designer_label            = "//p[normalize-space(text())='Enter designer name']"
    more_info_designer_input            = "//input[@name='designer' and @type='text']"

    # ── Golf course terms & conditions section ────────────────────────────────────
    gc_terms_title                      = "//p[normalize-space(text())='Golf course terms & conditions']"
    gc_terms_subtitle                   = "//p[normalize-space(text())='Include terms & conditions for players to read when they confirm their bookings.']"
    gc_terms_editor                     = "(//div[contains(@class,'ql-editor')])[last()]"

    # ── Golf course keywords section ──────────────────────────────────────────────
    gc_keywords_title                   = "//p[normalize-space(text())='Golf course keywords']"
    gc_keywords_subtitle                = "//p[normalize-space(text())='Include multiple keywords for this golf course to make it easier for players to search']"
    gc_keywords_input                   = "//input[@type='text' and @placeholder='Press enter to add tags']"
    gc_keywords_tags_list               = "//ul[@id='tags']"
    
    
    # ── Membership type settings ──────────────────────────────────────────────────
    membership_type_title               = "//p[normalize-space(text())='Membership type settings 1']"
    membership_enable_toggle            = "//p[normalize-space(text())='Enable this membership']/ancestor::div[contains(@class,'flex items-start')]//input[@type='checkbox']"
    membership_connect_course_label     = "//p[normalize-space(text())='Connect golf course']"
    membership_connect_course_select    = "//select[.//option[normalize-space(text())='Select golf course to connect']]"

    # ── Tee time operational time section ─────────────────────────────────────────
    tt_operational_time_title           = "//p[normalize-space(text())='Tee time operational time']"
    tt_daytime_label                    = "//p[normalize-space(text())='Daytime operational time (default)']"
    tt_daytime_start_hh                 = "(//label[@for='operational-time']/following-sibling::div//input[@placeholder='HH'])[1]"
    tt_daytime_start_mm                 = "(//label[@for='operational-time']/following-sibling::div//input[@placeholder='MM'])[1]"
    tt_daytime_end_hh                   = "(//label[@for='operational-time']/following-sibling::div//input[@placeholder='HH'])[2]"
    tt_daytime_end_mm                   = "(//label[@for='operational-time']/following-sibling::div//input[@placeholder='MM'])[2]"
    tt_daytime_interval_label           = "(//p[normalize-space(text())='Time interval'])[1]"
    tt_daytime_interval_input           = "(//label[@for='time-interval']/following-sibling::div//input[@type='number'])[1]"

    # ── Night golf section ────────────────────────────────────────────────────────
    tt_enable_night_golf_label          = "//p[normalize-space(text())='Enable night golf session']"
    tt_enable_night_golf_desc           = "//p[normalize-space(text())='When enabled, golf course will a separate nighttime operational time']"
    tt_enable_night_golf_toggle         = "//p[normalize-space(text())='Enable night golf session']/ancestor::div[contains(@class,'flex items-start')]//input[@type='checkbox']"
    tt_nighttime_label                  = "//p[normalize-space(text())='Nighttime operational time']"
    tt_nighttime_start_hh               = "(//label[@for='night-operational-time']/following-sibling::div//input[@placeholder='HH'])[1]"
    tt_nighttime_start_mm               = "(//label[@for='night-operational-time']/following-sibling::div//input[@placeholder='MM'])[1]"
    tt_nighttime_end_hh                 = "(//label[@for='night-operational-time']/following-sibling::div//input[@placeholder='HH'])[2]"
    tt_nighttime_end_mm                 = "(//label[@for='night-operational-time']/following-sibling::div//input[@placeholder='MM'])[2]"
    tt_nighttime_interval_label         = "(//p[normalize-space(text())='Time interval'])[2]"
    tt_nighttime_interval_input         = "(//label[@for='night-time-interval']/following-sibling::div//input[@type='number'])[1]"

    # ── Tee time advanced settings section ────────────────────────────────────────
    tt_earliest_booking_label           = "//p[normalize-space(text())='Earliest booking time']"
    tt_earliest_booking_desc            = "//p[normalize-space(text())='When toggled on, you can set when the latest time available is for player to book']"
    tt_earliest_booking_toggle          = "//p[normalize-space(text())='Earliest booking time']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    tt_players_must_book_label          = "//p[normalize-space(text())='Players must book latest']"
    tt_players_must_book_input          = "//p[normalize-space(text())='Players must book latest']/following-sibling::div//input[@type='number']"
    tt_players_must_book_unit_select    = "//p[normalize-space(text())='Players must book latest']/following-sibling::div//select"

    # ── Minimum players section ───────────────────────────────────────────────────
    tt_min_players_label                = "//p[normalize-space(text())='Minimum players for booking']"
    tt_min_players_desc                 = "//p[normalize-space(text())='When toggled on, you can set the minimum players required to make a tee time booking']"
    tt_min_players_toggle               = "//p[normalize-space(text())='Minimum players for booking']/ancestor::div[contains(@class,'flex items-start')]//input[@type='checkbox']"
    tt_add_min_players_condition_btn    = "//button[contains(normalize-space(text()),'Add minimum players condition')]"

    # ── Tee time post-payment disclaimer ─────────────────────────────────────────
    tt_post_payment_label               = "//p[normalize-space(text())='Post-payment disclaimer']"
    tt_post_payment_desc                = "//p[normalize-space(text())='Show a different disclaimer after user has made payment on the golf course']"
    tt_post_payment_toggle              = "//p[normalize-space(text())='Post-payment disclaimer']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"
    tt_post_payment_disclaimer_label    = "//p[normalize-space(text())='Disclaimer' and contains(@class,'text-[#6E3FF3]')]"
    tt_post_payment_disclaimer_textarea = "(//textarea[@placeholder='Enter disclaimer message...'])[last()]"
    
    
    # ── Add new golf course header ────────────────────────────────────────────────
    add_gc_header_title                 = "//p[normalize-space(text())='Add new golf course']"
    add_gc_header_close_btn             = "//header//button[.//path[contains(@d,'M6 18L18 6M6 6l12 12')]]"
    add_gc_header_previous_btn          = "//header//button[normalize-space(text())='Previous']"
    add_gc_header_finish_save_btn       = "//header//button[normalize-space(text())='Finish & save golf course']"
    # ── Add new golf course header — continue button ──────────────────────────────
    add_gc_header_continue_btn          = "//header//button[normalize-space(text())='Continue']"