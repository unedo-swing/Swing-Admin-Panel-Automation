class PromoCodeListLocators:
    # ── Promo codes list page ─────────────────────────────────────────────────────
    promo_list_page_title               = "//p[normalize-space(text())='Promo codes']"
    promo_list_page_subtitle            = "//p[normalize-space(text())='General promo codes that can be shared anywhere for players to use for their bookings.']"
    promo_list_search_input             = "//input[@placeholder='Find promo codes']"

    # ── More actions dropdown ─────────────────────────────────────────────────────
    promo_list_more_actions_btn         = "//label[contains(normalize-space(text()),'More actions')]"
    promo_list_export_xlsx_btn          = "//button[contains(normalize-space(text()),'Export promo list as XLSX')]"
    promo_list_bulk_create_btn          = "//button[contains(normalize-space(text()),'Bulk create / duplicate promo')]"
    promo_list_bulk_history_btn         = "//button[contains(normalize-space(text()),'See bulk duplicate history')]"
    promo_list_inject_promos_btn        = "//button[contains(normalize-space(text()),'Inject promos into users')]"
    promo_list_injected_history_btn     = "//button[contains(normalize-space(text()),'See injected history')]"

    # ── Create button ─────────────────────────────────────────────────────────────
    promo_list_create_btn               = "//button[normalize-space(text())='Create new promo code']"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_promo_list_number                = "//th[normalize-space(text())='#']"
    th_promo_list_title                 = "//th[normalize-space(text())='Title']"
    th_promo_list_code                  = "//th[normalize-space(text())='Code']"
    th_promo_list_amount                = "//th[normalize-space(text())='Amount']"
    th_promo_list_date_validity         = "//th[normalize-space(text())='Date Validity']"
    th_promo_list_promo_type            = "//th[normalize-space(text())='Promo code type']"
    th_promo_list_category              = "//th[normalize-space(text())='Category']"

    # ── Table — all rows ──────────────────────────────────────────────────────────
    promo_list_tbl_all_rows             = "//tbody/tr"

    # ── Table — row by promo code ─────────────────────────────────────────────────
    promo_list_tbl_row_by_code          = "//td[normalize-space(text())='%s']/ancestor::tr[1]"

    # ── Column — title (anchor) ───────────────────────────────────────────────────
    promo_list_tbl_col_title            = "//td[normalize-space(text())='%s']/preceding-sibling::td[contains(@class,'text-left')]"

    # ── Column — code ─────────────────────────────────────────────────────────────
    promo_list_tbl_col_code             = "//td[normalize-space(text())='%s']"

    # ── Column — amount (by code) ─────────────────────────────────────────────────
    promo_list_tbl_col_amount           = "//td[normalize-space(text())='%s']/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column — date validity (by code) ─────────────────────────────────────────
    promo_list_tbl_col_date_validity    = "//td[normalize-space(text())='%s']/following-sibling::td[2][normalize-space(text())='%s']"

    # ── Column — promo type (by code) ────────────────────────────────────────────
    promo_list_tbl_col_promo_type       = "//td[normalize-space(text())='%s']/following-sibling::td[3][normalize-space(text())='%s']"

    # ── Column — category (by code) ──────────────────────────────────────────────
    promo_list_tbl_col_category         = "//td[normalize-space(text())='%s']/following-sibling::td[4][normalize-space(text())='%s']"

    # ── Action dropdown (by code) ─────────────────────────────────────────────────
    promo_list_tbl_action_dropdown      = "//td[normalize-space(text())='%s']/following-sibling::td[5]//label"
    promo_list_tbl_action_modify        = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Modify promo code')]"
    promo_list_tbl_action_duplicate     = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Duplicate promo')]"
    promo_list_tbl_action_delete        = "//td[normalize-space(text())='%s']/following-sibling::td[5]//a[contains(normalize-space(text()),'Delete promo code')]"