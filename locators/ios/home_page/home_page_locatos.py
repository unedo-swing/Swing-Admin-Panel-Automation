class HomePageLocators:
    # --- Header ---
    btn_menu = "//XCUIElementTypeImage[@name='Search...']/parent::XCUIElementTypeOther/preceding-sibling::XCUIElementTypeButton"
    field_search = "//XCUIElementTypeImage[@name='Search...']"
    label_filter_country = "//XCUIElementTypeImage[@name='Search...']/following-sibling::XCUIElementTypeOther//XCUIElementTypeOther"
    icon_filter_id_leading = "//XCUIElementTypeOther[@name='ID']/following-sibling::XCUIElementTypeImage[1]"
    icon_filter_id_chevron = "//XCUIElementTypeOther[@name='ID']/following-sibling::XCUIElementTypeImage[2]"
    btn_notification = "//XCUIElementTypeImage[@name='Search...']/parent::XCUIElementTypeOther/following-sibling::XCUIElementTypeButton"

    # --- Banner ---
    img_banner = "//XCUIElementTypeImage[@width='342' and @height='171']"
    dots_banner_indicator = "//XCUIElementTypeStaticText[contains(@name,'How would you like to swing')]/preceding-sibling::XCUIElementTypeOther[@accessible='true'][1]"

    # --- Greeting ---
    label_greeting = "//XCUIElementTypeStaticText[contains(@name,'How would you like to swing today')]"

    # --- Info Cards ---
    card_subscription = "//XCUIElementTypeOther[starts-with(@name,'Renews')]"
    icon_subscription_logo = "//XCUIElementTypeOther[starts-with(@name,'Renews')]/following-sibling::XCUIElementTypeImage[1]"
    icon_subscription_chevron = "//XCUIElementTypeOther[starts-with(@name,'Renews')]/following-sibling::XCUIElementTypeImage[2]"

    card_credits = "//XCUIElementTypeOther[contains(@name,'credits')]"
    icon_credits_logo = "//XCUIElementTypeOther[contains(@name,'credits')]/following-sibling::XCUIElementTypeImage[1]"
    icon_credits_chevron = "//XCUIElementTypeOther[contains(@name,'credits')]/following-sibling::XCUIElementTypeImage[2]"

    # --- Quick Action Menu ---
    # NOTE: original @name='Book\ntee time' (etc.) used a literal "\n" (backslash-n) in the
    # XPath string, which never matches the real newline character in the accessibility
    # label. Switched to contains() on the distinguishing part of the label instead.
    scroll_quick_action = "//XCUIElementTypeImage[contains(@name,'tee time')]/preceding-sibling::XCUIElementTypeScrollView"
    menu_book_tee_time = "//XCUIElementTypeImage[contains(@name,'tee time')]"
    menu_register_events = "//XCUIElementTypeImage[contains(@name,'tee time')]/following-sibling::XCUIElementTypeImage[contains(@name,'events')]"
    menu_book_virtual_golf = "//XCUIElementTypeImage[contains(@name,'events')]/following-sibling::XCUIElementTypeImage[contains(@name,'virtual golf')]"
    menu_book_driving_range = "//XCUIElementTypeImage[contains(@name,'events')]/following-sibling::XCUIElementTypeImage[contains(@name,'driving range')]"
    menu_marketplace = "//XCUIElementTypeImage[contains(@name,'driving range')]/following-sibling::XCUIElementTypeImage[contains(@name,'marketplace')]"

    # --- Referral Card ---
    card_referral = "//XCUIElementTypeOther[contains(@name,'Swing Credits when')]"
    label_referral_status = "//XCUIElementTypeOther[contains(@name,'No referrals yet')]"
    icon_referral = "//XCUIElementTypeOther[contains(@name,'Swing Credits when')]/following-sibling::XCUIElementTypeImage[1]"

    # --- Bottom Navigation ---
    tab_home = "//XCUIElementTypeButton[starts-with(@name,'Home')]"
    tab_activity = "//XCUIElementTypeButton[starts-with(@name,'Home')]/following-sibling::XCUIElementTypeButton[starts-with(@name,'Activity')]"
    tab_account = "//XCUIElementTypeButton[starts-with(@name,'Activity')]/following-sibling::XCUIElementTypeButton[starts-with(@name,'Account')]"
    tab_selected = "//XCUIElementTypeButton[contains(@traits,'Selected')]"

    # --- Containers ---
    container_tab_bar = "//XCUIElementTypeButton[starts-with(@name,'Home')]/parent::XCUIElementTypeOther"
    container_header = "//XCUIElementTypeImage[@name='Search...']/ancestor::XCUIElementTypeOther[@height='844'][1]"
    container_main_scroll = "//XCUIElementTypeStaticText[contains(@name,'How would you like to swing')]/preceding::XCUIElementTypeScrollView[1]"

    # --- Referral Card ---
    img_referral_banner = "//XCUIElementTypeOther[contains(@name,'Swing Credits when')]/following-sibling::XCUIElementTypeImage[1]"
    icon_referral_info = "//XCUIElementTypeOther[contains(@name,'Swing Credits when')]/following-sibling::XCUIElementTypeImage[2]"
    btn_refer_a_friend = "//XCUIElementTypeImage[@name='Refer a friend']"
    label_referral_credits_earned = "//XCUIElementTypeOther[contains(@name,'Swing Credits earned')]"

    # --- Menu List ---
    menu_whats_new = "//XCUIElementTypeImage[contains(@name,\"What's new\")]"
    menu_follow_instagram = "//XCUIElementTypeImage[contains(@name,'Follow us on Instagram')]"
    menu_request_golf_venue = "//XCUIElementTypeImage[contains(@name,'Request a golf venue')]"
    menu_give_feedback = "//XCUIElementTypeImage[contains(@name,'Give us feedback')]"
    menu_contact_support = "//XCUIElementTypeImage[contains(@name,'Contact Swing support')]"

    # --- Relational (anchored) ---
    menu_follow_instagram_after_whats_new = "//XCUIElementTypeImage[contains(@name,\"What's new\")]/following-sibling::XCUIElementTypeImage[contains(@name,'Follow us on Instagram')]"
    menu_request_venue_after_instagram = "//XCUIElementTypeImage[contains(@name,'Follow us on Instagram')]/following-sibling::XCUIElementTypeImage[contains(@name,'Request a golf venue')]"
    menu_feedback_after_request_venue = "//XCUIElementTypeImage[contains(@name,'Request a golf venue')]/following-sibling::XCUIElementTypeImage[contains(@name,'Give us feedback')]"
    menu_support_after_feedback = "//XCUIElementTypeImage[contains(@name,'Give us feedback')]/following-sibling::XCUIElementTypeImage[contains(@name,'Contact Swing support')]"
    btn_refer_a_friend_in_card = "//XCUIElementTypeOther[contains(@name,'Swing Credits when')]/following-sibling::XCUIElementTypeImage[@name='Refer a friend']"

    # --- Containers ---
    container_referral_card = "//XCUIElementTypeImage[@name='Refer a friend']/parent::XCUIElementTypeOther"
    container_menu_list = "//XCUIElementTypeImage[contains(@name,\"What's new\")]/parent::XCUIElementTypeOther"