class DrivingRangeDetailsLocators:
    # --- Header ---
    title_driving_range_details = "//XCUIElementTypeOther[@name='Driving range details']"
    btn_back = "//XCUIElementTypeOther[@name='Driving range details']/preceding-sibling::XCUIElementTypeButton[1]"
    btn_share = "//XCUIElementTypeOther[@name='Driving range details']/following-sibling::XCUIElementTypeButton[1]"

    # --- Pull to Refresh ---
    container_refresh = "//XCUIElementTypeOther[@name='Refresh']"

    # --- Banner ---
    img_venue_banner = "//XCUIElementTypeStaticText[@name='%s']/preceding::XCUIElementTypeImage[1]"
    dots_banner_indicator = "//XCUIElementTypeStaticText[@name='%s']/preceding-sibling::XCUIElementTypeOther[@accessible='true'][1]"
    scroll_detail = "//XCUIElementTypeStaticText[@name='%s']/preceding-sibling::XCUIElementTypeScrollView"

    # --- Venue Info ---
    label_venue_name = "//XCUIElementTypeStaticText[@name='%s']"
    icon_venue_location = "//XCUIElementTypeStaticText[@name='%s']/following-sibling::XCUIElementTypeImage[1]"
    label_venue_location = "//XCUIElementTypeStaticText[contains(@name,'Indonesia')]"
    label_venue_separator = "//XCUIElementTypeStaticText[@name='•']"
    icon_venue_distance = "//XCUIElementTypeStaticText[@name='•']/following-sibling::XCUIElementTypeImage[1]"
    label_venue_distance = "//XCUIElementTypeStaticText[contains(@name,'km away')]"

    # --- Promo Section ---
    scroll_promo = "//XCUIElementTypeImage[contains(@name,'Swing Pass Exclusive')]/ancestor::XCUIElementTypeScrollView[1]"
    card_promo = "//XCUIElementTypeImage[contains(@name,'%s')]"
    card_promo_first = "(//XCUIElementTypeImage[contains(@name,'Promo')])[1]"
    container_promo = "//XCUIElementTypeImage[contains(@name,'%s')]/parent::XCUIElementTypeOther"
    btn_promo_status = "//XCUIElementTypeImage[contains(@name,'%s')]/following-sibling::XCUIElementTypeButton[1]"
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

    # --- Bay Type Tab ---
    tab_bay_type = "//XCUIElementTypeImage[contains(@name,'%s')]"
    tab_bay_type_regular = "//XCUIElementTypeImage[contains(@name,'Regular')]"
    tab_bay_type_vip = "//XCUIElementTypeImage[contains(@name,'VIP')]"
    tab_bay_type_vvip = "//XCUIElementTypeImage[contains(@name,'VVIP')]"
    tab_bay_type_suites = "//XCUIElementTypeImage[contains(@name,'Suites')]"
    tab_bay_type_selected = "//XCUIElementTypeImage[contains(@traits,'Selected') and contains(@name,'Tab')]"

    # --- Time & Duration ---
    label_select_time_duration = "//XCUIElementTypeStaticText[@name='Select time & duration']"

    # --- Footer ---
    btn_book_driving_range = "//XCUIElementTypeButton[@name='Book driving range']"
    btn_book_driving_range_disabled = "//XCUIElementTypeButton[@name='Book driving range' and @enabled='false']"
    btn_book_driving_range_enabled = "//XCUIElementTypeButton[@name='Book driving range' and @enabled='true']"


    # --- Date Picker (day cells) ---
    btn_date = "//XCUIElementTypeButton[@name='%s']"
    label_day_name = "//XCUIElementTypeStaticText[@name='%s']"

    # --- Maintenance Notice ---
    label_maintenance_notice = "//XCUIElementTypeImage[@name = '%s']"

    # --- Select Time & Duration ---
    label_select_time_duration = "//XCUIElementTypeStaticText[@name='Select time & duration']"
    slot_time = "//XCUIElementTypeStaticText[@name='%s']"
    container_time_slots = "//XCUIElementTypeStaticText[@name='06:00']/parent::XCUIElementTypeOther"
    message_unavailability_text = "//XCUIElementTypeImage[@name='%s']"

    # --- Duration ---
    label_duration = "//XCUIElementTypeStaticText[@name='Duration']"
    option_duration = "//XCUIElementTypeStaticText[@name='%s']"
    option_duration_60 = "//XCUIElementTypeStaticText[@name='60 min']"
    option_duration_120 = "//XCUIElementTypeStaticText[@name='120 min']"
    option_duration_180 = "//XCUIElementTypeStaticText[@name='180 min']"
    option_duration_240 = "//XCUIElementTypeStaticText[@name='240 min']"

    # --- Price List ---
    label_price_row = "//XCUIElementTypeStaticText[contains(@name,'%s')]"
    label_price_60 = "//XCUIElementTypeStaticText[contains(@name,'60 minutes')]"
    label_price_120 = "//XCUIElementTypeStaticText[contains(@name,'120 minutes')]"
    label_price_180 = "//XCUIElementTypeStaticText[contains(@name,'180 minutes')]"
    label_price_240 = "//XCUIElementTypeStaticText[contains(@name,'240 minutes')]"
    btn_see_complete_pricelist = "//XCUIElementTypeButton[@name='See complete pricelist']"
    btn_see_bay_profile = "//XCUIElementTypeButton[@name='See bay profile']"

    # --- Location ---
    label_location = "//XCUIElementTypeStaticText[@name='Location']"
    label_location_address = "//XCUIElementTypeStaticText[@name='Location']/following-sibling::XCUIElementTypeStaticText[1]"
    label_location_distance = "//XCUIElementTypeStaticText[contains(@name,'from your location')]"
    img_static_map = "//XCUIElementTypeWebView[contains(@name,'platform_view')]//XCUIElementTypeImage"
    btn_view_on_google_maps = "//XCUIElementTypeButton[@name='View on Google Maps']"
