class FeaturedPromosLocators:
   
    featured_promos_tab_driving_range    = "//div[contains(@class,'tabs')]/a[normalize-space(text())='Driving range & virtual golf']"
    featured_promos_tab_golf_course      = "//div[contains(@class,'tabs')]/a[normalize-space(text())='Golf course']"
    featured_promos_tab_tournament       = "//div[contains(@class,'tabs')]/a[normalize-space(text())='Tournament']"
    featured_promos_tab_marketplace      = "//div[contains(@class,'tabs')]/a[normalize-space(text())='Marketplace']"
    featured_promos_find_promos_code_input = "//input[@placeholder = 'Find promo codes']"
    featured_promos_golf_course_td = "//td[normalize-space() = '%s']"
    featured_promos_tournament_td = "//td[normalize-space() = '%s']"
    featured_promos_close_btn = "//div[contains(@class,'absolute top-0')]//button"
    featured_promos_course_title_text = "//p[text()='%s']"
    # Row title by promo name (verify visible)
    featured_promos_row_title_by_name = "//p[text()='%s']"
    featured_promos_row_expiry_by_name = "//p[text()='%s']/following-sibling::p"
    featured_promos_delete_btn_by_name = "//p[text()='%s']/ancestor::div[contains(@class,'mb-5 mt-2')]//div[contains(@class,'cursor-pointer')][.//svg]"
    featured_promos_drag_handle_by_name = "//p[text()='%s']/ancestor::div[contains(@class,'cursor-grab')]//div[contains(@class,'w-7')]"
    featured_promos_row_by_name = "//p[text()='%s']/ancestor::div[contains(@class,'cursor-grab')]"
    featured_promos_add_btn = "//p[text()='Add a promo']"
    
    # The select's container, scoped by sibling "Cancel" text (structural anchor, avoids relying on the numeric id)
    promo_select_control = "//p[text()='Cancel']/preceding-sibling::div"

    # Placeholder / search input, scoped the same way
    promo_select_search_input = "//p[text()='Cancel']/preceding-sibling::div//input[@role='combobox']"

    # Cancel button
    promo_select_cancel_btn = "//p[text()='Cancel']"