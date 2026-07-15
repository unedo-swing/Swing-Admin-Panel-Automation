class CreateNewGolfCourseLocators:
    # Close menu button
    close_menu_btn = "//button[.//span[text()='Close menu']]"

    # Page title (verify)
    add_new_golf_course_title = "//p[text()='Add new golf course']"

    # Navigation buttons
    previous_btn = "//button[text()='Previous']"
    continue_btn = "//button[text()='Continue']"
    
    # Top-level sidebar item
    golf_course_profile_nav_btn = "//button[text()='Golf course profile']"

    # Expandable section toggles
    driving_range_section_toggle = "//button[.//span[text()='Driving range']]"
    tee_time_section_toggle = "//button[.//span[text()='Tee time']]"

    # Sub-items (Driving range)
    driving_range_photos_btn = "//button[text()='Driving range photos']"
    driving_range_settings_btn = "//button[text()='Driving range settings']"
    rentals_addons_btn = "//button[text()='Rentals & add-ons']"

    # Sub-items (Tee time)
    tee_time_profile_btn = "//button[text()='Tee time profile']"
    tee_time_settings_btn = "//button[text()='Tee time settings']"
    tee_time_addons_btn = "//button[text()='Tee time add-ons']"
    
    # Section heading
    golf_course_profile_heading = "//p[text()='Golf course profile']"

    # Golf course name input
    golf_course_name_input = "//input[@placeholder='Enter golf course name']"

    # Toggles (by stable id — most reliable)
    driving_range_service_toggle = "//input[@id='gc-profile-toggle-driving-range']"
    show_driving_range_toggle = "//input[@id='gc-profile-toggle-show-driving-range']"
    tee_time_service_toggle = "//input[@id='gc-profile-toggle-tee-time']"
    show_golf_course_toggle = "//input[@id='gc-profile-toggle-show-tee-time']"
    virtual_tag_toggle = "//input[@id='gc-profile-toggle-virtual-tag']"

    # Timezone select
    timezone_select = "//select[@name='timezone']"
    timezone_option_by_value = "//select[@name='timezone']/option[@value='%s']"
    # usage: timezone_option_by_value % "Asia/Jakarta"

    # Location & Address
    location_address_label = "//p[contains(., 'Location & Address')]"
    location_no_location_text = "//p[text()=' No location']"
    add_location_btn = "//button[text()='Add location']"
    
    # Modal title & close
    edit_location_modal_title = "//p[text()='Edit location']"
    edit_location_modal_close_btn = "//div[@role='dialog']//span[.//svg]/parent::span"

    # Search input (address search box overlay on the map)
    location_search_input = "//input[@role='combobox' and contains(@id,'headlessui-combobox-input')]"

    # Footer actions
    edit_location_cancel_btn = "//button[text()='Cancel']"
    confirm_location_pin_btn = "//button[text()='Confirm location pin']"
    
    # Street input
    street_label = "//label[text()='Street']"
    street_input = "//input[@placeholder='Enter street name here']"

    # City (react-select, editable)
    city_label = "//p[text()='City']"
    city_select_search_input = "//input[@id='react-select-3-input']"

    # State (react-select, disabled)
    state_label = "//p[text()='State']"
    state_select_search_input = "//input[@id='react-select-4-input']"

    # Zip Code input
    zip_code_label = "//label[text()='Zip Code']"
    zip_code_input = "//input[@placeholder='00000']"

    # Country (react-select, disabled)
    country_label = "//p[text()='Country']"
    country_select_search_input = "//input[@id='react-select-5-input']"
    country_selected_value = "//p[text()='Country']/following-sibling::div//div[contains(@class,'singleValue')]"
    
    address_form_previous_btn = "//button[text()='Previous']"
    finish_and_save_location_btn = "//button[text()='Finish and save location']"
    
    # Section heading
    online_status_heading = "//p[text()='Online status']"

    # Online status select (react-select)
    online_status_label = "//p[text()='Online status' and contains(@class,'label-text')]"
    online_status_selected_value = "//p[text()='Online status' and contains(@class,'label-text')]/following-sibling::div//div[contains(@class,'singleValue')]"
    online_status_search_input = "//input[@id='react-select-2-input']"
    online_status_hidden_input = "//input[@name='status' and @type='hidden']"

    # Helper text
    online_status_helper_text = "//p[text()='Players will be able to make online booking on the Swing app.']"
    
    # Section heading
    root_accounts_heading = "//p[text()='Root accounts']"

    # "Add another root account" button
    add_root_account_btn = "//button[text()='+ Add another root account']"

    # Root account card by index (1-based)
    root_account_card_by_index = "(//div[contains(@class,'mb-5 rounded-md border border-[#E4E4EB]')])[%s]"
    # usage: root_account_card_by_index % "1"

    # Fields within a card, by index
    root_account_first_name_by_index = "(//div[contains(@class,'mb-5 rounded-md border border-[#E4E4EB]')])[%s]//input[@name='first_name']"
    root_account_last_name_by_index = "(//div[contains(@class,'mb-5 rounded-md border border-[#E4E4EB]')])[%s]//input[@name='last_name']"
    root_account_email_by_index = "(//div[contains(@class,'mb-5 rounded-md border border-[#E4E4EB]')])[%s]//input[@name='email']"
    root_account_password_by_index = "(//div[contains(@class,'mb-5 rounded-md border border-[#E4E4EB]')])[%s]//input[@name='password']"
    root_account_show_password_btn_by_index = "(//div[contains(@class,'mb-5 rounded-md border border-[#E4E4EB]')])[%s]//input[@name='password']/following-sibling::p"

    # Delete button by explicit index-based id (0-based, matches the id attribute directly)
    root_account_delete_btn_by_id_index = "//div[@id='gc-profile-btn-delete-root-account-%s']"
    # usage: root_account_delete_btn_by_id_index % "0"
    
    # Section heading
    driving_range_photos_heading = "//p[text()='Driving range Photos']"

    # Cover photo
    cover_photo_label = "//p[text()='Cover photo']"
    cover_photo_change_btn = "//label[@for='cover']"
    dr_cover_photo_file_input = "//input[@id='cover']"
    cover_photo_placeholder_img = "//label[@for='cover']/following-sibling::div//img"

    # All photos section heading
    all_photos_heading = "//p[text()='All photos']"

    # Photo slot file input by index (0-8)
    photo_slot_file_input_by_index = "//input[@id='%s']"
    # usage: photo_slot_file_input_by_index % "0"

    # Photo slot label/dropzone by index
    photo_slot_label_by_index = "//label[@for='%s']"
    # usage: photo_slot_label_by_index % "0"

    # "Upload photo" text within a slot, by index
    photo_slot_upload_text_by_index = "//label[@for='%s']//p[text()='Upload photo']"
    # usage: photo_slot_upload_text_by_index % "0"
    
    
    # Section heading
    driving_range_keywords_heading = "//p[text()='Driving range keywords']"

    # Tags container (verify)
    tags_list = "//ul[@id='tags']"

    # Tag input (fill + press Enter to add)
    tags_input = "//input[@placeholder='Press enter to add tags']"
    
    # Section heading
    bay_settings_heading = "//p[text()='Bay settings']"

    # Bay settings select (react-select)
    bay_settings_label = "//p[text()='Bay settings' and contains(@class,'label-text')]"
    bay_settings_selected_value = "//p[text()='Bay settings' and contains(@class,'label-text')]/following-sibling::div//div[contains(@class,'singleValue')]"
    bay_settings_search_input = "//input[@id='react-select-6-input']"
    
    # Section heading
    bay_profile_heading = "//p[text()='Bay Profile']"

    # Enable toggle
    enable_bay_profile_toggle = "//input[@name='enableByProfile']"

    # Bay description (Quill editor)
    bay_descriptions_label = "//label[text()='Bay descriptions']"
    bay_description_editor_content = "//label[text()='Bay descriptions']/following-sibling::div//div[contains(@class,'ql-editor')]"

    # Bay photos section
    bay_photos_heading = "//p[text()='Bay photos']"

    # Photo slot file input by index (uses the correctly-namespaced id)
    bay_photo_slot_file_input_by_index = "//input[@id='bayProfilePhoto%s']"
    # usage: bay_photo_slot_file_input_by_index % "0"

    # Photo slot label by index
    bay_photo_slot_label_by_index = "//label[@for='bayProfilePhoto%s']"
    # usage: bay_photo_slot_label_by_index % "0"
    
    # Section heading
    driving_range_time_slots_heading = "//p[text()='Driving range time & slots']"

    # Operational time
    operational_time_start_input = "//input[@name='operational_time_start']"
    operational_time_end_input = "//input[@name='operational_time_end']"
    operational_hours_helper_text = "//p[text()='Driving range operates for 6 hours in a day']"

    # Time interval
    time_interval_input = "//input[@name='time_interval']"

    # Number of bays
    number_of_bay_input = "//input[@name='number_of_bay']"
    
    # Section heading
    driving_range_published_rate_heading = "//p[text()='Driving range published rate']"

    # Pricing type (react-select)
    pricing_type_selected_value = "//p[contains(., 'Pricing type')]/following-sibling::div//div[contains(@class,'singleValue')]"
    pricing_type_search_input = "//input[@id='react-select-7-input']"
    pricing_type_helper_text = "//p[text()='Pricing will be determined based on ball amount purchased by players']"

    # Enable pricing schemes toggle
    enable_pricing_schemes_toggle = "//p[text()='Enable pricing schemes']/parent::div/following-sibling::div//input[@type='checkbox']"

    # Pricing scheme dropdown trigger
    pricing_scheme_dropdown_trigger = "//label[@tabindex='0'][.//span[text()='New pricing scheme']]"
    add_new_pricing_scheme_btn = "//button[text()='+ Add new pricing scheme']"

    # Pricing scheme name
    pricing_scheme_name_input = "//input[@name='name']"
    remove_pricing_scheme_btn = "//div[contains(., 'Remove pricing scheme')]"

    # Time range active
    scheme_time_start_input = "//input[@name='time_start']"
    scheme_time_end_input = "//input[@name='time_end']"

    # Days active checkboxes
    day_checkbox_by_value = "//input[@type='checkbox' and @value='%s']"
    # usage: day_checkbox_by_value % "MONDAY"

    monday_checkbox = "//input[@value='MONDAY']"
    tuesday_checkbox = "//input[@value='TUESDAY']"
    wednesday_checkbox = "//input[@value='WEDNESDAY']"
    thursday_checkbox = "//input[@value='THURSDAY']"
    friday_checkbox = "//input[@value='FRIDAY']"
    saturday_checkbox = "//input[@value='SATURDAY']"
    sunday_checkbox = "//input[@value='SUNDAY']"

    # Ball set label
    ball_set_label = "//label[text()='Ball set']"

    # Ball set row inputs by index (1-based)
    ball_set_amount_by_index = "(//input[@name='title_value'])[%s]"
    # usage: ball_set_amount_by_index % "1"

    ball_set_price_by_index = "(//input[@name='amount'])[%s]"
    # usage: ball_set_price_by_index % "1"

    ball_set_delete_btn_by_index = "(//input[@name='amount'])[%s]/parent::div/following-sibling::div[contains(@class,'cursor-pointer')]"
    # usage: ball_set_delete_btn_by_index % "1"

    add_another_ball_set_btn = "//p[text()='Add another ball set']"

    # Min/max ball amount
    minimum_ball_amount_input = "//input[@name='minimum_ball_amount']"
    maximum_ball_amount_input = "//input[@name='maximum_ball_amount']"
    min_amount_helper_text = "//p[text()='Minimum amount is for each time slot selected by players and number of bays they selected.']"
    
    # Pricing type selected value now shows "Time based"
    pricing_type_selected_value = "//p[contains(., 'Pricing type')]/following-sibling::div//div[contains(@class,'singleValue')]"

    # Time slot row's fixed label (not editable) by index (1-based)
    time_slot_label_by_index = "(//div[contains(@class,'flex h-[52px] w-[240px] items-center justify-start p-3')])[%s]/p"
    # usage: time_slot_label_by_index % "1"   # -> "0 minutes"
    # usage: time_slot_label_by_index % "2"   # -> "60 minutes"

    time_slot_price_by_label = "//p[normalize-space() = '%s']/parent::div/following-sibling::div//input[@name='amount']"

    # Price input for a time slot row, by index (1-based)
    time_slot_price_by_index = "(//input[@name='amount'])[%s]"
    # usage: time_slot_price_by_index % "1"

    # Delete button for a time slot row, by index
    time_slot_delete_btn_by_index = "(//input[@name='amount'])[%s]/parent::div/following-sibling::div[contains(@class,'cursor-pointer')]"
    # usage: time_slot_delete_btn_by_index % "1"

    # "Add another time set" button (dynamic label showing next interval e.g. "60 minutes")
    add_another_time_set_btn = "//p[contains(text(),'Add another time set')]"
    
    # Section heading
    advanced_settings_heading = "//p[text()='Advanced settings']"

    # Generic toggle by row title (reusable across this section)
    toggle_by_row_title = "//p[text()='%s']/parent::div/following-sibling::div//input[@type='checkbox']"
    # usage: toggle_by_row_title % "Bay limit"

    # Static toggles
    bay_limit_toggle = "//p[text()='Bay limit']/parent::div/following-sibling::div//input[@type='checkbox']"
    earliest_booking_time_toggle = "//p[text()='Earliest booking time']/parent::div/following-sibling::div//input[@type='checkbox']"
    number_of_bookings_limit_toggle = "//p[text()='Number of bookings limit']/parent::div/following-sibling::div//input[@type='checkbox']"
    agree_terms_checkbox_toggle = "//p[text()='Agree terms & conditions checkbox']/parent::div/following-sibling::div//input[@type='checkbox']"

    # Bay limit value
    bay_limit_value_input = "//input[@name='bay_limit_value']"
    bay_limit_helper_text = "//p[contains(text(),'Players can only select maximum')]"

    # Earliest booking time — "Players must book at least" value
    earliest_booking_days_input = "//label[text()='Players must book at least ']/following-sibling::div//input[@type='number']"
    earliest_booking_unit_toggle = "//label[text()='Players must book at least ']/following-sibling::div//input[@type='number']/following-sibling::p"
    earliest_booking_select = "//li[normalize-space() = '%s']"

    # Number of bookings limit value
    number_of_bookings_limit_input = "//input[@name='number_of_bay']"
    
    # Section heading
    terms_conditions_heading = "//p[text()='Driving range terms & conditions']"

    # Editor label
    terms_conditions_label = "//label[text()='Terms & conditions']"

    # Rich text content area
    terms_conditions_editor_content = "//label[text()='Terms & conditions']/following-sibling::div//div[contains(@class,'ql-editor')]"

    # Toolbar buttons (scoped to this editor)
    terms_conditions_bold_btn = "//label[text()='Terms & conditions']/following-sibling::div//button[contains(@class,'ql-bold')]"
    terms_conditions_italic_btn = "//label[text()='Terms & conditions']/following-sibling::div//button[contains(@class,'ql-italic')]"
    terms_conditions_underline_btn = "//label[text()='Terms & conditions']/following-sibling::div//button[contains(@class,'ql-underline')]"
    terms_conditions_link_btn = "//label[text()='Terms & conditions']/following-sibling::div//button[contains(@class,'ql-link')]"
    terms_conditions_ordered_list_btn = "//label[text()='Terms & conditions']/following-sibling::div//button[contains(@class,'ql-list') and @value='ordered']"
    terms_conditions_bullet_list_btn = "//label[text()='Terms & conditions']/following-sibling::div//button[contains(@class,'ql-list') and @value='bullet']"
    terms_conditions_clean_format_btn = "//label[text()='Terms & conditions']/following-sibling::div//button[contains(@class,'ql-clean')]"
    
    # Section heading
    post_payment_disclaimer_heading = "//p[text()='Post-payment disclaimer']"

    # Toggle
    post_payment_disclaimer_toggle = "//p[text()='Post-payment disclaimer']/parent::div/following-sibling::label//input[@type='checkbox']"

    # Disclaimer label & textarea
    disclaimer_label = "//p[text()='Disclaimer']"
    disclaimer_textarea = "//textarea[@placeholder='Enter disclaimer message...']"
    
    # Dropdown menu items
    minutes_before_option = "//li[text()='minutes before']"
    days_before_option = "//li[text()='days before']"
    
    # Section heading
    cancellations_reschedules_heading = "//p[text()='Cancellations & reschedules']"

    # Top-level toggles
    allow_cancellation_toggle = "//input[@name='allow_cancellation']"
    allow_reschedule_toggle = "//input[@name='allow_reschedule']"

    # "Add another condition" buttons
    add_cancellation_condition_btn = "//p[text()='Add another cancellation condition']"
    add_reschedule_condition_btn = "//p[text()='Add another reschedule condition']"
    
    # Default row (first condition, no delete icon)
    cancellation_default_refund_input = "(//input[@name='refund_percentage'])[1]"
    cancellation_default_promo_status_search_input = "//input[@id='react-select-5-input']"

    # Additional condition rows (2nd onward) — index refers to position among "duration" rows (only in extra rows)
    cancellation_condition_duration_by_index = "(//input[@name='duration'])[%s]"
    # usage: cancellation_condition_duration_by_index % "1"   # first extra cancellation condition

    cancellation_condition_duration_unit_btn_by_index = "(//input[@name='duration'])[%s]/parent::div//div[@role='button']"
    # usage: cancellation_condition_duration_unit_btn_by_index % "1"

    cancellation_condition_refund_by_index = "(//input[@name='refund_percentage'])[%s]"
    # usage: cancellation_condition_refund_by_index % "2"   # 2nd refund_percentage on the page (1st extra condition)

    cancellation_condition_delete_icon_by_index = "(//p[text()='... before booking, refund ...'])[%s]/ancestor::div[contains(@class,'grid-cols-3')]/following-sibling::div[contains(@class,'absolute')]//svg"
    # usage: cancellation_condition_delete_icon_by_index % "1"
    
    # Default row
    reschedule_default_status_search_input = "//input[@id='react-select-6-input']"
    reschedule_default_charge_fee_input = "(//input[@name='charge_fee'])[1]"

    # Additional condition rows
    reschedule_condition_duration_by_index = "(//label[text()='If reschedule...']/following-sibling::div//input[@name='duration'])[%s]"
    # usage: reschedule_condition_duration_by_index % "1"

    reschedule_condition_charge_fee_by_index = "(//input[@name='charge_fee'])[%s]"
    # usage: reschedule_condition_charge_fee_by_index % "2"   # 2nd charge_fee (1st extra reschedule condition)

    reschedule_condition_delete_icon_by_index = "(//p[text()='... before booking, then it is...'])[%s]/ancestor::div[contains(@class,'grid-cols-3')]/following-sibling::div[contains(@class,'absolute')]//svg"
    
    duration_unit_option_by_text = "//li[.//a[text()='%s']]"
    # usage: duration_unit_option_by_text % "Days"

    duration_unit_trigger_by_index = "(//div[@role='button'][text()='days' or text()='minutes'])[%s]"
    # usage: duration_unit_trigger_by_index % "1"
    
    # Section heading
    rentals_addons_heading = "//p[text()='Rentals & add-ons']"
    rentals_addons_item_list_label = "//p[text()='Rentals & add-ons item list']"

    # Row inputs by index (1-based)
    rentals_addon_name_by_index = "(//input[@name='name'])[%s]"
    # usage: rentals_addon_name_by_index % "1"

    rentals_addon_amount_by_index = "(//input[@name='amount'])[%s]"
    # usage: rentals_addon_amount_by_index % "1"

    rentals_addon_delete_btn_by_index = "(//input[@name='amount'])[%s]/parent::div/following-sibling::div[contains(@class,'cursor-pointer')]"
    # usage: rentals_addon_delete_btn_by_index % "1"

    # "Add another rentals & add-ons" button
    add_another_rentals_addon_btn = "//p[text()='Add another rentals & add-ons']"
    
    # Section heading
    about_tee_time_heading = "//p[text()='About tee time']"

    # Editor label
    about_golf_course_label_tee_time = "//label[text()='About golf course']"

    # Rich text content area, scoped to this section's container
    tee_time_editor_content = "//p[text()='About tee time']/following::div[contains(@class,'ql-editor')][1]"
    
    # Section heading
    tee_time_photos_heading = "//p[text()='Tee time photos']"

    # Cover photo
    cover_photo_label = "//label[contains(., 'Cover photo')]"
    cover_photo_change_btn = "//button[text()='Change photo']"
    cover_photo_file_input = "//input[@name='logoUrl' and @accept='image/png, image/gif, image/jpeg']"

    # All photos section
    all_photos_heading = "//p[text()='All photos']"

    # Photo slot file input by position (1-based) — ONLY reliable option since id/name are duplicated
    tee_time_photo_slot_file_input_by_index = "(//input[@id='changePhoto'])[%s]"
    # usage: tee_time_photo_slot_file_input_by_index % "1"
    
    # Section heading
    amenities_heading = "//p[text()='Amenities']"

    # Generic amenity checkbox by label text
    amenity_checkbox_by_text = "//span[@class='label-text' and text()='%s']/preceding-sibling::input[@type='checkbox']"
    # usage: amenity_checkbox_by_text % "Night golf"
    
    amenity_accommodation = "//span[text()='Accommodation']/preceding-sibling::input"
    amenity_caddy_golf_carts = "//span[text()='Caddy & golf carts']/preceding-sibling::input"
    amenity_club_rental = "//span[text()='Club rental']/preceding-sibling::input"
    amenity_club_valet = "//span[text()='Club valet']/preceding-sibling::input"
    amenity_golf_lessons = "//span[text()='Golf lessons']/preceding-sibling::input"
    amenity_health_club = "//span[text()='Health club']/preceding-sibling::input"
    amenity_locker_room = "//span[text()='Locker room']/preceding-sibling::input"
    amenity_night_golf = "//span[text()='Night golf']/preceding-sibling::input"
    amenity_pro_shop = "//span[text()='Pro shop']/preceding-sibling::input"
    amenity_restaurant_dining = "//span[text()='Restaurant & dining']/preceding-sibling::input"
    amenity_shoe_rental = "//span[text()='Shoe rental']/preceding-sibling::input"
    amenity_spa_massage = "//span[text()='Spa & massage']/preceding-sibling::input"
    
    # Section heading
    more_information_heading = "//p[text()='More information']"

    # Course info fields (all by name)
    number_of_holes_input = "//input[@name='number_of_holes']"
    par_input = "//input[@name='par']"
    length_in_meter_input = "//input[@name='length_in_meter']"
    established_year_input = "//input[@name='established_year']"
    course_type_input = "//input[@name='course_type']"
    grass_type_input = "//input[@name='grass_type']"
    designer_input = "//input[@name='designer']"

    # Embedded "Golf course terms & conditions" heading
    golf_course_terms_conditions_heading = "//p[text()='Golf course terms & conditions']"

    # Quill editor, scoped to this specific T&C section (to avoid collision with earlier T&C sections)
    golf_course_terms_editor_content = "//p[text()='Golf course terms & conditions']/parent::div/following-sibling::div//div[contains(@class,'ql-editor')]"

    # Golf course keywords section
    golf_course_keywords_heading = "//p[text()='Golf course keywords']"
    golf_course_keywords_tags_list = "//p[text()='Golf course keywords']/parent::div/following-sibling::div//ul[@id='tags']"
    golf_course_keywords_input = "//p[text()='Golf course keywords']/parent::div/following-sibling::div//input[@placeholder='Press enter to add tags']"
    
    # Section heading
    tee_time_operational_time_heading = "//p[text()='Tee time operational time']"

    # Daytime operational time (default) — scoped to its own label
    daytime_label = "//p[text()='Daytime operational time (default)']"
    daytime_start_hour_input = "//p[text()='Daytime operational time (default)']/parent::label/following-sibling::div//input[@placeholder='HH'][1]"
    daytime_start_minute_input = "//p[text()='Daytime operational time (default)']/parent::label/following-sibling::div//input[@placeholder='MM'][1]"
    daytime_end_hour_input = "//p[text()='Daytime operational time (default)']/parent::label/following-sibling::div//input[@placeholder='HH'][2]"
    daytime_end_minute_input = "//p[text()='Daytime operational time (default)']/parent::label/following-sibling::div//input[@placeholder='MM'][2]"

    # Time interval (daytime) — first "Time interval" label on the page
    daytime_time_interval_input = "(//p[text()='Time interval'])[1]/parent::label/following-sibling::div//input[@type='number']"

    # Enable night golf session toggle
    enable_night_golf_toggle = "//p[text()='Enable night golf session']/parent::div/following-sibling::div//input[@type='checkbox']"

    # Nighttime operational time
    nighttime_label = "//p[text()='Nighttime operational time']"
    nighttime_start_hour_input = "//p[text()='Nighttime operational time']/parent::label/following-sibling::div//input[@placeholder='HH'][1]"
    nighttime_start_minute_input = "//p[text()='Nighttime operational time']/parent::label/following-sibling::div//input[@placeholder='MM'][1]"
    nighttime_end_hour_input = "//p[text()='Nighttime operational time']/parent::label/following-sibling::div//input[@placeholder='HH'][2]"
    nighttime_end_minute_input = "//p[text()='Nighttime operational time']/parent::label/following-sibling::div//input[@placeholder='MM'][2]"

    # Time interval (nighttime) — second "Time interval" label on the page
    nighttime_time_interval_input = "(//p[text()='Time interval'])[2]/parent::label/following-sibling::div//input[@type='number']"
    
    # Section heading
    advanced_settings_heading = "//p[text()='Advanced settings']"

    # Earliest booking time toggle
    earliest_booking_time_toggle = "//p[text()='Earliest booking time']/parent::div/following-sibling::div//input[@type='checkbox']"

    # Players must book latest — number + unit select
    book_latest_number_input = "//p[text()='Players must book latest']/parent::label/following-sibling::div//input[@type='number']"
    book_latest_unit_select = "//p[text()='Players must book latest']/parent::label/following-sibling::div//select"

    # Minimum players for booking toggle
    minimum_players_toggle = "//p[text()='Minimum players for booking']/parent::div/following-sibling::div//input[@type='checkbox']"
    add_minimum_players_condition_btn = "//button[contains(., 'Add minimum players condition')]"

    # Post-payment disclaimer toggle (tee time variant)
    post_payment_disclaimer_toggle_tee_time = "//p[text()='Post-payment disclaimer']/parent::div/following-sibling::input[@type='checkbox']"

    # Disclaimer textarea
    disclaimer_textarea = "//textarea[@placeholder='Enter disclaimer message...']"
    
    # Modal header
    add_min_players_modal_title = "//h2[text()='Add minimum players condition']"
    add_min_players_modal_close_btn = "//h2[text()='Add minimum players condition']/preceding-sibling::button"

    # Minimum player select
    minimum_player_label = "//label[text()='Minimum player']"
    minimum_player_select = "//label[text()='Minimum player']/following-sibling::div//select"

    # Time range condition
    time_range_condition_label = "//label[text()='Time range condition']"
    time_range_start_hour_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][1]"
    time_range_start_minute_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][2]"
    time_range_end_hour_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][3]"
    time_range_end_minute_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][4]"

    # Days condition
    days_condition_label = "//label[text()='Days condition']"

    # Generic day checkbox by span label text
    day_condition_checkbox_by_text = "//span[text()='%s']/parent::label//input[@type='checkbox']"
    # usage: day_condition_checkbox_by_text % "Monday"

    # Static day checkboxes
    monday_condition_checkbox = "//span[text()='Monday']/parent::label//input[@type='checkbox']"
    tuesday_condition_checkbox = "//span[text()='Tuesday']/parent::label//input[@type='checkbox']"
    wednesday_condition_checkbox = "//span[text()='Wednesday']/parent::label//input[@type='checkbox']"
    thursday_condition_checkbox = "//span[text()='Thursday']/parent::label//input[@type='checkbox']"
    friday_condition_checkbox = "//span[text()='Friday']/parent::label//input[@type='checkbox']"
    saturday_condition_checkbox = "//span[text()='Saturday']/parent::label//input[@type='checkbox']"
    sunday_condition_checkbox = "//span[text()='Sunday']/parent::label//input[@type='checkbox']"
    public_holiday_condition_checkbox = "//span[text()='Public Holiday']/parent::label//input[@type='checkbox']"

    # Footer actions
    add_min_players_cancel_btn = "//button[text()='Cancel']"
    save_min_players_condition_btn = "//button[text()='Save minimum players condition']"
    
    # Modal header
    add_min_players_modal_title = "//h2[text()='Add minimum players condition']"
    add_min_players_modal_close_btn = "//h2[text()='Add minimum players condition']/preceding-sibling::button"

    # Minimum player select
    minimum_player_label = "//label[text()='Minimum player']"
    minimum_player_select = "//label[text()='Minimum player']/following-sibling::div//select"

    # Time range condition
    time_range_condition_label = "//label[text()='Time range condition']"
    time_range_start_hour_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][1]"
    time_range_start_minute_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][2]"
    time_range_end_hour_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][3]"
    time_range_end_minute_input = "//label[text()='Time range condition']/following-sibling::div//input[@placeholder='00'][4]"

    # Days condition
    days_condition_label = "//label[text()='Days condition']"

    # Generic day checkbox by span label text
    day_condition_checkbox_by_text = "//span[text()='%s']/parent::label//input[@type='checkbox']"
    # usage: day_condition_checkbox_by_text % "Monday"

    # Static day checkboxes
    monday_condition_checkbox = "//span[text()='Monday']/parent::label//input[@type='checkbox']"
    tuesday_condition_checkbox = "//span[text()='Tuesday']/parent::label//input[@type='checkbox']"
    wednesday_condition_checkbox = "//span[text()='Wednesday']/parent::label//input[@type='checkbox']"
    thursday_condition_checkbox = "//span[text()='Thursday']/parent::label//input[@type='checkbox']"
    friday_condition_checkbox = "//span[text()='Friday']/parent::label//input[@type='checkbox']"
    saturday_condition_checkbox = "//span[text()='Saturday']/parent::label//input[@type='checkbox']"
    sunday_condition_checkbox = "//span[text()='Sunday']/parent::label//input[@type='checkbox']"
    public_holiday_condition_checkbox = "//span[text()='Public Holiday']/parent::label//input[@type='checkbox']"

    # Footer actions
    add_min_players_cancel_btn = "//button[text()='Cancel']"
    save_min_players_condition_btn = "//button[text()='Save minimum players condition']"
    
    # Section heading
    tee_time_addons_heading = "//p[text()='Tee time add-ons']"

    # Item list row inputs by index (1-based)
    tee_time_addon_name_by_index = "(//p[text()='Tee time add-ons item list']/following-sibling::div//input[@name='name'])[%s]"
    # usage: tee_time_addon_name_by_index % "1"

    tee_time_addon_amount_by_index = "(//p[text()='Tee time add-ons item list']/following-sibling::div//input[@name='amount'])[%s]"
    # usage: tee_time_addon_amount_by_index % "1"

    add_another_addon_btn = "//p[text()='Add another rentals & add-ons']"

    # Included in price checkboxes
    included_in_price_label = "//p[text()='Included in price']"
    included_in_price_checkbox_by_text = "//span[text()='%s']/parent::label//input[@type='checkbox']"
    # usage: included_in_price_checkbox_by_text % "Cart"

    green_fee_checkbox = "//span[text()='Green fee']/parent::label//input[@type='checkbox']"
    cart_checkbox = "//span[text()='Cart']/parent::label//input[@type='checkbox']"
    caddy_checkbox = "//span[text()='Caddy']/parent::label//input[@type='checkbox']"
    insurance_checkbox = "//span[text()='Insurance']/parent::label//input[@type='checkbox']"

    # Validation error text
    select_at_least_one_error = "//div[contains(., 'Select at least one item included in price')]"
    
    # Section heading
    tee_time_addons_heading = "//p[text()='Tee time add-ons']"

    # Item list row inputs by index (1-based)
    tee_time_addon_name_by_index = "(//p[text()='Tee time add-ons item list']/following-sibling::div//input[@name='name'])[%s]"
    # usage: tee_time_addon_name_by_index % "1"

    tee_time_addon_amount_by_index = "(//p[text()='Tee time add-ons item list']/following-sibling::div//input[@name='amount'])[%s]"
    # usage: tee_time_addon_amount_by_index % "1"

    add_another_addon_btn = "//p[text()='Add another rentals & add-ons']"

    # Included in price checkboxes
    included_in_price_label = "//p[text()='Included in price']"
    included_in_price_checkbox_by_text = "//span[text()='%s']/parent::label//input[@type='checkbox']"
    # usage: included_in_price_checkbox_by_text % "Cart"

    green_fee_checkbox = "//span[text()='Green fee']/parent::label//input[@type='checkbox']"
    cart_checkbox = "//span[text()='Cart']/parent::label//input[@type='checkbox']"
    caddy_checkbox = "//span[text()='Caddy']/parent::label//input[@type='checkbox']"
    insurance_checkbox = "//span[text()='Insurance']/parent::label//input[@type='checkbox']"

    # Validation error text
    select_at_least_one_error = "//div[contains(., 'Select at least one item included in price')]"
    
    
    # Section heading
    about_driving_range_heading = "//p[text()='About driving range']"

    # Editor label (scoped to this heading's container)
    driving_range_about_editor_content = "//p[text()='About driving range']/following::div[contains(@class,'ql-editor')][1]"
    
    
    # Bay settings value (now "Multiple")
    bay_settings_helper_text = "//p[text()='Driving range has multiple bay types']"

    # Bay type tabs container
    bay_type_tabs_container = "//div[@id='bays']"

    # Bay type tab by index (0-based, matches the tab's own id attribute)
    bay_type_tab_by_id_index = "//div[@id='bays']//div[@id='%s']"
    # usage: bay_type_tab_by_id_index % "0"

    # Bay type tab by visible name text
    bay_type_tab_by_text = "//div[@id='bays']//div[text()='%s']"
    # usage: bay_type_tab_by_text % "New bay type"

    # "+ Add new bay type" button
    add_new_bay_type_btn = "//button[text()='+ Add new bay type']"

    # Bay type name field (within "Driving range time & slots" section)
    bay_type_name_input = "//input[@name='name' and @value='New bay type']"
    # safer generic version, scoped by label:
    bay_type_name_input_scoped = "//label[.//text()='Bay type name']/following-sibling::div//input[@name='name']"

    # Remove bay type action
    remove_bay_type_btn = "//div[contains(., 'Remove bay type')]"