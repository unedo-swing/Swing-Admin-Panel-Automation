class GolfCourseDetailsLocators:
    # --- Header ---
    title_golf_course_details = "//XCUIElementTypeOther[@name='Golf course details']"
    btn_back = "//XCUIElementTypeOther[@name='Golf course details']/preceding-sibling::XCUIElementTypeButton[1]"
    btn_share = "//XCUIElementTypeOther[@name='Golf course details']/following-sibling::XCUIElementTypeButton[1]"

    # --- Banner ---
    img_venue_banner = "//XCUIElementTypeStaticText[@name='%s']/preceding::XCUIElementTypeImage[1]"
    dots_banner_indicator = "//XCUIElementTypeStaticText[@name='%s']/preceding-sibling::XCUIElementTypeOther[@accessible='true'][1]"
    scroll_detail = "//XCUIElementTypeStaticText[@name='%s']/preceding-sibling::XCUIElementTypeScrollView"

    # --- Venue Info ---
    label_venue_name = "//XCUIElementTypeStaticText[@name='%s']"
    label_venue_name_rainbow = "//XCUIElementTypeStaticText[@name='%s']"
    icon_venue_location = "//XCUIElementTypeStaticText[@name='%s']/following-sibling::XCUIElementTypeImage[1]"
    label_venue_location = "//XCUIElementTypeStaticText[contains(@name,'%s')]"
    label_venue_separator = "//XCUIElementTypeStaticText[@name='•']"
    icon_venue_distance = "//XCUIElementTypeStaticText[@name='•']/following-sibling::XCUIElementTypeImage[1]"
    label_venue_distance = "//XCUIElementTypeStaticText[contains(@name,'km away')]"

    # --- Promo Section ---
    scroll_promo = "//XCUIElementTypeImage[contains(@name,'Valid until')]/preceding-sibling::XCUIElementTypeScrollView"
    card_promo = "//XCUIElementTypeImage[contains(@name,'%s')]"
    card_promo_first = "(//XCUIElementTypeImage[contains(@name,'Valid until')])[1]"
    container_promo = "//XCUIElementTypeImage[contains(@name,'%s')]/parent::XCUIElementTypeOther"
    btn_see_all_promo = "//XCUIElementTypeButton[@name='See all']"

    # --- Cashback Banner ---
    label_cashback_banner = "//XCUIElementTypeStaticText[contains(@name,'Promotional Cashback')]"
    icon_launching_offer = "//XCUIElementTypeStaticText[contains(@name,'Launching Offer valid until')]/preceding-sibling::XCUIElementTypeImage[1]"
    label_launching_offer = "//XCUIElementTypeStaticText[contains(@name,'Launching Offer valid until')]"

    # --- Date Picker ---
    button_open_calender = "//XCUIElementTypeStaticText[@name = '%s']/following-sibling::XCUIElementTypeButton[2]"
    button_arrow_left_calender = "//XCUIElementTypeStaticText[@name = '%s']/following-sibling::XCUIElementTypeButton[1]"
    button_arrow_right_calender = "//XCUIElementTypeStaticText[@name = '%s']/following-sibling::XCUIElementTypeButton[3]"
    button_date = "//XCUIElementTypeButton[contains(@name , '%s')]"
    button_date_calender = "//XCUIElementTypeStaticText[contains(@name , '%s')]"

    label_day_name = "//XCUIElementTypeStaticText[@name='%s']"
    btn_date = "//XCUIElementTypeButton[@name='%s']"
    btn_date_disabled = "//XCUIElementTypeButton[@name='%s' and @enabled='false']"
    btn_date_enabled = "//XCUIElementTypeButton[@name='%s' and @enabled='true']"

    # --- Session Tab ---
    tab_day_session = "//XCUIElementTypeImage[contains(@name,'Day Session')]"
    tab_night_session = "//XCUIElementTypeImage[contains(@name,'Day Session')]/following-sibling::XCUIElementTypeImage[contains(@name,'Night Session')]"
    tab_session_selected = "//XCUIElementTypeImage[contains(@traits,'Selected') and contains(@name,'Session')]"

    # --- Tee Time Slot ---
    label_select_preferred_tee_time = "//XCUIElementTypeStaticText[@name='Select preferred tee time']"
    slot_tee_time = "//XCUIElementTypeStaticText[contains(@name,'%s')]"
    slot_tee_time_first = "(//XCUIElementTypeStaticText[contains(@name,'Rp.')])[1]"
    slot_tee_time_by_index = "(//XCUIElementTypeStaticText[contains(@name,'Rp.')])[%s]"
    container_tee_time_list = "(//XCUIElementTypeStaticText[contains(@name,'Rp.')])[1]/parent::XCUIElementTypeOther"

    # --- Footer ---
    btn_book_tee_time = "//XCUIElementTypeButton[@name='Book tee time']"
    btn_book_tee_time_disabled = "//XCUIElementTypeButton[@name='Book tee time' and @enabled='false']"
    btn_book_tee_time_enabled = "//XCUIElementTypeButton[@name='Book tee time' and @enabled='true']"
    
    # --- Header ---
    title_select_date = "//XCUIElementTypeStaticText[@name='Select date']"
    btn_close_calendar = "//XCUIElementTypeStaticText[@name='Select date']/preceding-sibling::XCUIElementTypeButton[1]"
    btn_confirm_calendar = "//XCUIElementTypeStaticText[@name='Select date']/following-sibling::XCUIElementTypeButton[1]"
    label_scrim = "//XCUIElementTypeStaticText[@name='Scrim']"

    # --- Month Range ---
    label_month_range = "//XCUIElementTypeStaticText[contains(@name,' to ')]"
    label_month_range_dynamic = "//XCUIElementTypeStaticText[@name='%s']"

    # --- Weekday Header ---
    container_weekday_header = "//XCUIElementTypeStaticText[contains(@name,' to ')]/ancestor::XCUIElementTypeOther[2]/following-sibling::XCUIElementTypeOther[1]"
    label_weekday_by_index = "(//XCUIElementTypeStaticText[contains(@name,' to ')]/ancestor::XCUIElementTypeOther[2]/following-sibling::XCUIElementTypeOther[1]/XCUIElementTypeStaticText)[%s]"

    # --- Date Cell ---
    date_cell = "//XCUIElementTypeStaticText[@name='%s']"
    date_cell_enabled = "//XCUIElementTypeStaticText[@name='%s' and not(contains(@name,'Disabled'))]"
    date_cell_disabled = "//XCUIElementTypeStaticText[contains(@name,'%s') and contains(@name,'Disabled date')]"
    date_cell_first_enabled = "(//XCUIElementTypeStaticText[contains(@name,'2026') and not(contains(@name,'Disabled')) and not(contains(@name,' to '))])[1]"
    date_cell_by_index = "(//XCUIElementTypeStaticText[contains(@name,'2026') and not(contains(@name,' to '))])[%s]"

    # --- Containers ---
    container_calendar_grid = "//XCUIElementTypeStaticText[contains(@name,'01 July 2026')]/parent::XCUIElementTypeOther"
    scroll_calendar = "//XCUIElementTypeStaticText[contains(@name,'01 July 2026')]/ancestor::XCUIElementTypeOther[2]"
    
    # --- Preferred Tee Time ---
    btn_learn_more_preferred_tee_time = "//XCUIElementTypeButton[@name='Learn more about preferred tee time']"

    # --- Amenities ---
    label_amenities = "//XCUIElementTypeStaticText[@name='Amenities']"
    scroll_amenities = "//XCUIElementTypeStaticText[@name='Amenities']/following::XCUIElementTypeScrollView[1]"
    item_amenity = "//XCUIElementTypeStaticText[@name='Amenities']/following::XCUIElementTypeImage[@name='%s'][1]"
    item_amenity_by_index = "(//XCUIElementTypeStaticText[@name='Amenities']/following::XCUIElementTypeScrollView[1]/following-sibling::XCUIElementTypeImage)[%s]"
    container_amenities = "//XCUIElementTypeStaticText[@name='Amenities']/following::XCUIElementTypeScrollView[1]/parent::XCUIElementTypeOther"

    item_amenity_caddy_golf_carts = "//XCUIElementTypeImage[@name='Caddy & golf carts']"
    item_amenity_restaurant_dining = "//XCUIElementTypeImage[@name='Restaurant & dining']"
    item_amenity_health_club = "//XCUIElementTypeImage[@name='Health club']"
    item_amenity_club_valet = "//XCUIElementTypeImage[@name='Club valet']"
    item_amenity_shoe_rental = "//XCUIElementTypeImage[@name='Shoe rental']"
    item_amenity_locker_room = "//XCUIElementTypeImage[@name='Locker room']"
    item_amenity_golf_lessons = "//XCUIElementTypeImage[@name='Golf lessons']"
    item_amenity_accommodation = "//XCUIElementTypeImage[@name='Accommodation']"
    item_amenity_pro_shop = "//XCUIElementTypeImage[@name='Pro shop']"
    item_amenity_night_golf = "//XCUIElementTypeImage[@name='Night golf']"
    item_amenity_club_rental = "//XCUIElementTypeImage[@name='Club rental']"
    item_amenity_spa_massage = "//XCUIElementTypeImage[@name='Spa & massage']"

    # --- More Information ---
    label_more_information = "//XCUIElementTypeStaticText[@name='More information']"
    label_info_key = "//XCUIElementTypeStaticText[@name='%s']"
    label_info_value = "//XCUIElementTypeStaticText[@name='%s']/following-sibling::XCUIElementTypeStaticText[1]"
    container_info_row = "//XCUIElementTypeStaticText[@name='%s']/parent::XCUIElementTypeOther"
    container_more_information = "//XCUIElementTypeStaticText[@name='More information']/following-sibling::XCUIElementTypeOther[1]"

    label_info_holes = "//XCUIElementTypeStaticText[@name='Holes']"
    value_info_holes = "//XCUIElementTypeStaticText[@name='Holes']/following-sibling::XCUIElementTypeStaticText[1]"
    label_info_par = "//XCUIElementTypeStaticText[@name='Par']"
    value_info_par = "//XCUIElementTypeStaticText[@name='Par']/following-sibling::XCUIElementTypeStaticText[1]"
    label_info_length = "//XCUIElementTypeStaticText[@name='Length']"
    value_info_length = "//XCUIElementTypeStaticText[@name='Length']/following-sibling::XCUIElementTypeStaticText[1]"
    label_info_established_in = "//XCUIElementTypeStaticText[@name='Established in']"
    value_info_established_in = "//XCUIElementTypeStaticText[@name='Established in']/following-sibling::XCUIElementTypeStaticText[1]"
    label_info_course_type = "//XCUIElementTypeStaticText[@name='Course type']"
    value_info_course_type = "//XCUIElementTypeStaticText[@name='Course type']/following-sibling::XCUIElementTypeStaticText[1]"
    label_info_grass_type = "//XCUIElementTypeStaticText[@name='Grass type']"
    value_info_grass_type = "//XCUIElementTypeStaticText[@name='Grass type']/following-sibling::XCUIElementTypeStaticText[1]"
    label_info_designer = "//XCUIElementTypeStaticText[@name='Designer']"
    value_info_designer = "//XCUIElementTypeStaticText[@name='Designer']/following-sibling::XCUIElementTypeStaticText[1]"

    # --- Location ---
    label_location = "//XCUIElementTypeStaticText[@name='Location']"
    
    # --- Location ---
    label_location_address = "//XCUIElementTypeStaticText[@name='Location']/following-sibling::XCUIElementTypeStaticText[1]"
    icon_location_distance = "//XCUIElementTypeStaticText[contains(@name,'from your location')]/preceding-sibling::XCUIElementTypeImage[1]"
    label_location_distance = "//XCUIElementTypeStaticText[contains(@name,'from your location')]"
    img_static_map = "//XCUIElementTypeWebView[@name='platform_view[2]']//XCUIElementTypeImage"
    container_static_map = "//XCUIElementTypeOther[contains(@name,'staticmap')]"
    webview_map = "//XCUIElementTypeWebView[@name='platform_view[2]']"
    btn_view_on_google_maps = "//XCUIElementTypeButton[@name='View on Google Maps']"

    # --- About Golf Course ---
    label_about_golf_course = "//XCUIElementTypeStaticText[@name='About golf course']"
    label_about_description = "//XCUIElementTypeStaticText[@name='About golf course']/following-sibling::XCUIElementTypeStaticText[1]"
    
    # --- Maintenance Notice ---
    label_maintenance_notice = "//XCUIElementTypeImage[@name = '%s']"