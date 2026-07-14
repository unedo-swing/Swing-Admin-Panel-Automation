class UnavailabilityListLocators:
    # Close icon (click)
    unavailability_list_close_btn = "//img[@alt='close']"

    # Modal title (verify)
    unavailability_list_title = "//p[text()='Unavailability list']"
    
    # Section heading
    unavailability_finished_heading = "//p[text()='Finished']"

    # Entry container by index (1-based)
    unavailability_entry_by_index = "(//div[contains(@class,'my-3 flex items-center justify-between')])[%s]"
    # usage: unavailability_entry_by_index % "1"

    # Course name (with bay, if present) within an entry, by index
    unavailability_course_name_by_index = "(//div[contains(@class,'my-3 flex items-center justify-between')])[%s]//p[contains(@class,'font-normal')]"
    # usage: unavailability_course_name_by_index % "1"

    # Date range within an entry, by index (1st <li>)
    unavailability_date_range_by_index = "(//div[contains(@class,'my-3 flex items-center justify-between')])[%s]//li[1]"
    # usage: unavailability_date_range_by_index % "1"

    # Time range within an entry, by index (2nd <li>)
    unavailability_time_range_by_index = "(//div[contains(@class,'my-3 flex items-center justify-between')])[%s]//li[2]"
    # usage: unavailability_time_range_by_index % "1"
    
    driving_ranges_virtual_golfs_tab = "//p[text()='Driving ranges / Virtual golfs']"
    golf_courses_tee_times_tab = "//p[text()='Golf courses / Tee times']"
    
    set_new_unavailability_btn = "//button[text()='Set new unavailability']"
    
    
    # Modal header
    set_unavailability_modal_close_btn = "//img[@alt='close']"
    set_unavailability_modal_title = "//p[text()='Set new unavailability']"

    # Tabs
    driving_ranges_virtual_golfs_tab = "//p[text()='Driving ranges / Virtual golfs']"
    golf_courses_tee_times_tab = "//p[text()='Golf courses / Tee times']"

    # Location section
    location_section_heading = "//p[text()='Location']"
    location_label = "//p[text()='Location' and contains(@class,'label-text')]"
    location_select_placeholder = "//div[@id='react-select-3-placeholder']"
    location_select_search_input = "//p[normalize-space() = 'Location']/following-sibling::div//input"
    
    bay_type_label = "//p[text()='Bay type']"

    # React-select
    bay_type_placeholder = "//div[@id='react-select-3-placeholder']"
    bay_type_search_input = "//p[text()='Bay type']/following-sibling::div//input"

    # Date & time duration section
    date_time_duration_heading = "//p[text()='Date & time duration']"
    unavailable_date_range_label = "//p[text()='Unavailable date range']"
    start_date_input = "//input[@name='start_date']"
    end_date_input = "//input[@name='end_date']"
    tee_time_rules_warning_text = "//div[text()='Please set the tee time sessions rules first']"

    # Message section
    message_section_heading = "//p[text()='Message']"
    unavailability_message_label = "//label[text()='Unavailability message']"
    unavailability_message_textarea = "//textarea[@placeholder='Enter unavailability message']"

    # Footer actions
    set_unavailability_cancel_btn = "//button[text()='Cancel']"
    set_unavailability_save_btn = "//button[text()='Save unvailability']"
    
    # Time range label
    unavailable_time_range_label = "//p[text()='Unavailable time range']"

    # Time range inputs — scoped to the block, [1] = start group, [2] = end group
    start_time_hour_input = "(//p[text()='Unavailable time range']/following-sibling::div[1]//input[@placeholder='HH'])[1]"
    start_time_minute_input = "(//p[text()='Unavailable time range']/following-sibling::div[1]//input[@placeholder='MM'])[1]"
    end_time_hour_input = "(//p[text()='Unavailable time range']/following-sibling::div[1]//input[@placeholder='HH'])[2]"
    end_time_minute_input = "(//p[text()='Unavailable time range']/following-sibling::div[1]//input[@placeholder='MM'])[2]"
    
    # Section label
    unavailable_tee_times_label = "//label[text()='Unavailable tee times']"

    # Session "select all" checkboxes (the header row above each list)
    day_session_select_all_checkbox = "//span[text()='Day Session']/preceding-sibling::input[@type='checkbox']"
    night_session_select_all_checkbox = "//span[text()='Night Session']/preceding-sibling::input[@type='checkbox']"

    # Generic time slot checkbox by visible time range text
    tee_time_slot_checkbox_by_text = "//span[text()='%s']/preceding-sibling::input[@type='checkbox']"
    # usage: tee_time_slot_checkbox_by_text % "07:00 - 07:30"

    # Scoped to a specific session (Day/Night), in case identical time ranges ever appear in both
    tee_time_slot_checkbox_by_session_and_text = "//span[text()='%s']/ancestor::div[contains(@class,'flex-1 flex-col')][.//span[text()='%s']]//span[text()='%s']/preceding-sibling::input[@type='checkbox']"