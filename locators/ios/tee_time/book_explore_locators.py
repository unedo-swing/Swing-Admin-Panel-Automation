class BookExploreLocators:
    # --- Header ---
    btn_back = "//XCUIElementTypeStaticText[contains(@name,'Book & explore')]/preceding::XCUIElementTypeButton[1]"
    title_book_explore_tee_time = "//XCUIElementTypeStaticText[contains(@name,'Book & explore')]"
    img_header_banner = "//XCUIElementTypeStaticText[contains(@name,'Book & explore')]/preceding-sibling::XCUIElementTypeImage[1]"

    # --- Search ---
    field_search = "//XCUIElementTypeImage[@name='Search...']"
    label_filter_id = "//XCUIElementTypeImage[@name='Search...']/following-sibling::XCUIElementTypeOther//XCUIElementTypeOther"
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
    promo_cashback_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeImage[contains(@name,'cashback')]"
    container_venue = "//XCUIElementTypeOther[contains(@name,'%s')]/parent::XCUIElementTypeOther"
    card_venue_by_index = "(//XCUIElementTypeOther[contains(@name,'km away')])[%s]"

    # --- Venue List (static) ---
    card_venue_first = "(//XCUIElementTypeOther[contains(@name,'km away')])[1]"
    card_venue_last = "(//XCUIElementTypeOther[contains(@name,'km away')])[last()]"
    badge_swing_pass_first = "(//XCUIElementTypeImage[@name='Swing Pass'])[1]"
    card_venue_tio_golf = "//XCUIElementTypeOther[contains(@name,'Tio Golf Course')]"
    badge_swing_pass_tio_golf = "//XCUIElementTypeOther[contains(@name,'Tio Golf Course')]/following-sibling::XCUIElementTypeImage[@name='Swing Pass']"
    promo_discount_tio_golf = "//XCUIElementTypeOther[contains(@name,'Tio Golf Course')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeImage[@name='20% Off']"
    promo_cashback_tio_golf = "//XCUIElementTypeOther[contains(@name,'Tio Golf Course')]/following-sibling::XCUIElementTypeOther//XCUIElementTypeImage[@name='Up to 1% cashback']"
    card_venue_damai_indah_bsd1 = "//XCUIElementTypeOther[contains(@name,'Damai Indah Golf - BSD1')]"
    badge_swing_pass_damai_indah_bsd1 = "//XCUIElementTypeOther[contains(@name,'Damai Indah Golf - BSD1')]/following-sibling::XCUIElementTypeImage[@name='Swing Pass']"

    # --- Containers ---
    scroll_venue_list = "//XCUIElementTypeImage[@name='Search...']/preceding-sibling::XCUIElementTypeScrollView"
    container_search_bar = "//XCUIElementTypeImage[@name='Search...']/parent::XCUIElementTypeOther"
    container_filter_swing_pass = "//XCUIElementTypeImage[@name='Only show Swing Pass partners']/parent::XCUIElementTypeOther"
    container_venue_list = "(//XCUIElementTypeOther[contains(@name,'km away')])[1]/ancestor::XCUIElementTypeOther[3]"