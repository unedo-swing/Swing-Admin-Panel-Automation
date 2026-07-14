class SearchTeeTimeLocators:
    btn_back = "//XCUIElementTypeTextField/preceding::XCUIElementTypeButton[1]"
    container_search_bar = "//XCUIElementTypeTextField/preceding-sibling::XCUIElementTypeOther[1]"
    icon_search = "//XCUIElementTypeTextField/preceding-sibling::XCUIElementTypeImage[1]"
    field_search = "//XCUIElementTypeTextField"
    label_filter_country = "//XCUIElementTypeTextField/following-sibling::XCUIElementTypeOther//XCUIElementTypeOther"
    
    # --- Recent Searches ---
    label_your_recent_searches = "//XCUIElementTypeStaticText[@name='Your recent searches']"
    scroll_recent_searches = "//XCUIElementTypeStaticText[@name='Your recent searches']/preceding-sibling::XCUIElementTypeScrollView"
    item_recent_search = "//XCUIElementTypeButton[@name='%s']"
    item_recent_search_by_index = "(//XCUIElementTypeStaticText[@name='Your recent searches']/following::XCUIElementTypeButton)[%s]"
    item_recent_search_first = "(//XCUIElementTypeStaticText[@name='Your recent searches']/following::XCUIElementTypeButton)[1]"
    container_recent_search_item = "//XCUIElementTypeButton[@name='%s']/parent::XCUIElementTypeOther"
    container_recent_search_list = "//XCUIElementTypeStaticText[@name='Your recent searches']/following-sibling::XCUIElementTypeOther[1]"

    # --- Result Info ---
    label_result_count = "//XCUIElementTypeStaticText[contains(@name,'driving range (s) found for')]"
    label_result_count_by_keyword = "//XCUIElementTypeStaticText[contains(@name,'%s')]"
    scroll_search_result = "//XCUIElementTypeStaticText[contains(@name,'driving range (s) found for')]/preceding-sibling::XCUIElementTypeScrollView"

    # --- Result Item ---
    card_result_venue = "//XCUIElementTypeOther[contains(@name,'%s')]"
    img_result_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeImage[1]"
    icon_result_venue_dot = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeImage[2]"
    icon_result_venue_bookmark = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeImage[3]"
    container_result_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/parent::XCUIElementTypeOther"