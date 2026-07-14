class BookExploreLocators:

    # --- Header ---
    btn_back = "//XCUIElementTypeStaticText[contains(@name,'Book & explore')]/preceding::XCUIElementTypeButton[1]"
    title_book_explore_driving_range = "//XCUIElementTypeStaticText[contains(@name,'Book & explore')]"
    img_header_banner = "//XCUIElementTypeStaticText[contains(@name,'Book & explore')]/preceding-sibling::XCUIElementTypeImage[1]"

    # --- Search ---
    field_search = "//XCUIElementTypeImage[@name='Search...']"
    label_filter_id = "//XCUIElementTypeOther[@name='ID']"
    icon_filter_id_leading = "//XCUIElementTypeOther[@name='ID']/following-sibling::XCUIElementTypeImage[1]"
    icon_filter_id_chevron = "//XCUIElementTypeOther[@name='ID']/following-sibling::XCUIElementTypeImage[2]"

    # --- Filter Swing Pass ---
    label_only_swing_pass_partners = "//XCUIElementTypeImage[@name='Only show Swing Pass partners']"
    switch_only_swing_pass_partners = "//XCUIElementTypeImage[@name='Only show Swing Pass partners']/following-sibling::XCUIElementTypeSwitch"

    # --- Venue List (dynamic) ---
    card_venue = "//XCUIElementTypeOther[contains(@name,'%s')]"
    img_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeImage[not(@name)]"
    badge_swing_pass_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeImage[@name='Swing Pass']"
    promo_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeImage[@name='%s']"
    promo_discount_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeImage[contains(@name,'Off')]"
    promo_cashback_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeImage[contains(@name,'cashback')]"
    container_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/parent::XCUIElementTypeOther"
    card_venue_by_index = "(//XCUIElementTypeOther[contains(@name,'km away')])[%s]"


    # --- Containers ---
    scroll_venue_list = "//XCUIElementTypeImage[@name='Search...']/preceding-sibling::XCUIElementTypeScrollView"
    container_search_bar = "//XCUIElementTypeImage[@name='Search...']/parent::XCUIElementTypeOther"
    container_filter_swing_pass = "//XCUIElementTypeImage[@name='Only show Swing Pass partners']/parent::XCUIElementTypeOther"
    container_venue_list = "(//XCUIElementTypeOther[contains(@name,'km away')])[1]/ancestor::XCUIElementTypeOther[3]"