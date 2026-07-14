class FeaturedPromosLocators:
    # --- Header ---
    title_featured_promos = "//XCUIElementTypeOther[@name='Featured promos']"
    btn_back = "//XCUIElementTypeOther[@name='Featured promos']/preceding-sibling::XCUIElementTypeButton[1]"

    # --- Info Banner ---
    banner_auto_claim_info = "//XCUIElementTypeImage[contains(@name,'automatically claimed')]"

    # --- Promo Card ---
    card_promo = "//XCUIElementTypeImage[contains(@name,'%s')]"
    label_promo_quota = "//XCUIElementTypeImage[contains(@name,'%s')]/following-sibling::XCUIElementTypeStaticText[1]"
    container_promo = "//XCUIElementTypeImage[contains(@name,'%s')]/parent::XCUIElementTypeOther"
    card_promo_by_index = "(//XCUIElementTypeImage[contains(@name,'Validity')])[%s]"
    card_promo_first = "(//XCUIElementTypeImage[contains(@name,'Validity')])[1]"

    # card_promo_automation_tee_time = "//XCUIElementTypeImage[contains(@name,'[Testing] Automation Tee time Promo')]"
    # label_promo_quota_automation = "//XCUIElementTypeImage[contains(@name,'[Testing] Automation Tee time Promo')]/following-sibling::XCUIElementTypeStaticText[1]"

    # --- Containers ---
    scroll_promo_list = "//XCUIElementTypeOther[@name='Featured promos']/following::XCUIElementTypeScrollView[1]"
    container_promo_list = "//XCUIElementTypeImage[contains(@name,'automatically claimed')]/parent::XCUIElementTypeOther"