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
    promo_list_tbl_action_dropdown_code      = "//td[normalize-space(text())='%s']/following-sibling::td[5]//label"
    promo_list_tbl_action_modify_code        = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Modify promo code')]"
    promo_list_tbl_action_duplicate_code     = "//td[normalize-space(text())='%s']/following-sibling::td[5]//div[contains(normalize-space(text()),'Duplicate promo')]"
    promo_list_tbl_action_delete_code        = "//td[normalize-space(text())='%s']/following-sibling::td[5]//a[contains(normalize-space(text()),'Delete promo code')]"
    
    
    promo_list_tbl_action_dropdown_name      = "//td[normalize-space(text())='%s']/following-sibling::td[6]//label"
    promo_list_tbl_action_modify_name       = "//td[normalize-space(text())='%s']/following-sibling::td[6]//div[contains(normalize-space(text()),'Modify promo code')]"
    promo_list_tbl_action_duplicate_name     = "//td[normalize-space(text())='%s']/following-sibling::td[6]//div[contains(normalize-space(text()),'Duplicate promo')]"
    promo_list_tbl_action_delete_name        = "//td[normalize-space(text())='%s']/following-sibling::td[6]//a[contains(normalize-space(text()),'Delete promo code')]"
    
    
    
    delete_promo_modal_title = "//h3[text()='Delete Promo ?']"
    delete_promo_modal_confirm_btn = "//button[text()='Delete promo code']"
    delete_promo_modal_go_back_btn = "//button[text()='Go back']"
    
    
    # Modal title & close
    bulk_duplicate_modal_title = "//h2[text()='Bulk create / duplicate promo']"
    bulk_duplicate_modal_close_btn = "//button[@aria-label='Close']"

    # Original promo to duplicate (react-select)
    bulk_duplicate_original_promo_label = "//label[text()='Original promo to duplicate']"
    bulk_duplicate_original_promo_selected_value = "//label[text()='Original promo to duplicate']/following-sibling::div//div[contains(@class,'singleValue')]"
    bulk_duplicate_original_promo_search_input = "//label[text()='Original promo to duplicate']/following-sibling::div//input[@role='combobox']"
    bulk_duplicate_country_hint_text = "//p[text()='Showing promos for Indonesia']"

    # Notes textarea
    bulk_duplicate_notes_textarea = "//textarea[@placeholder='Enter notes']"

    # Starting / ending number
    bulk_duplicate_starting_number_input = "//label[text()='Starting number']/following-sibling::input"
    bulk_duplicate_ending_number_input = "//input[@placeholder='Enter ending number']"

    # Suffix option radios
    bulk_duplicate_suffix_random_radio = "//label[contains(., 'Random')]/input[@type='radio']"
    bulk_duplicate_suffix_predetermined_radio = "//label[contains(., 'Predetermined')]/input[@type='radio']"

    # Suffix character length
    bulk_duplicate_suffix_length_input = "//label[text()='Suffix character length']/following-sibling::div//input"

    # "Keep original promo in the batch" checkbox
    bulk_duplicate_keep_original_checkbox = "//label[contains(., 'Keep original promo in the batch')]/input[@type='checkbox']"

    # Preview section
    bulk_duplicate_preview_label = "//p[text()='Bulk duplicate preview']"

    # Footer actions
    bulk_duplicate_cancel_btn = "//button[text()='Cancel']"
    bulk_duplicate_confirm_btn = "//button[text()='Duplicate promo']"
    
    bulk_history_modal_title = "//h2[text()='Bulk duplicate history']"
    bulk_history_modal_close_btn = "//button[@aria-label='Close']"
    
    bulk_history_promo_code_status = "(//p[contains(@class,'uppercase')][text()='%s']/ancestor::div[contains(@class,'rounded-lg border border-slate-200 bg-white p-4')])//span[1]"
    bulk_history_card_by_code = "(//p[contains(@class,'uppercase')][text()='%s']/ancestor::div[contains(@class,'rounded-lg border border-slate-200 bg-white p-4')])[1]"
    bulk_history_export_by_xlsx = "(//p[contains(@class,'uppercase')][text()='%s']/ancestor::div[contains(@class,'rounded-lg border border-slate-200 bg-white p-4')])//button[1]"
    # usage: bulk_history_card_by_code % "DRBULK"
    
    # Modal title & close
    inject_promo_modal_title = "//h2[text()='Inject promos into users']"
    inject_promo_modal_close_btn = "//button[@aria-label='Close']"

    # Tabs
    inject_promo_single_tab = "//button[text()='Single inject']"
    inject_promo_bulk_excel_tab = "//button[text()='Bulk inject (Excel)']"

    # Promo to inject (react-select)
    inject_promo_select_label = "//label[text()='Promo to inject']"
    inject_promo_country_hint_text = "//p[text()='Showing promos for Indonesia']"
    inject_promo_select_placeholder = "//div[@id='react-select-4-placeholder']"
    inject_promo_select_search_input = "//input[@id='react-select-4-input']"

    # User picker (custom dropdown button, not react-select)
    inject_promo_user_label = "//label[text()='User']"
    inject_promo_user_select_btn = "//span[text()='Select user to be inject with promo']/parent::button"

    # Warning/info note
    inject_promo_warning_text = "//span[text()='Promos injected will override any validation of quotas and maximum usage.']"

    # Footer actions
    inject_promo_cancel_btn = "//button[text()='Cancel']"
    inject_promo_confirm_btn = "//button[text()='Inject promo']"
    
    # Instructions text
    inject_promo_bulk_instructions_text = "//p[contains(., 'Download the provided template')]"

    # Download template button
    inject_promo_download_template_btn = "//button[contains(., 'Download template')]"

    # File upload dropzone (click to trigger picker, or use set_input_files on the hidden input)
    inject_promo_upload_dropzone = "//p[text()='Upload excel file']/parent::div"
    inject_promo_upload_file_input = "//input[@type='file' and @accept='.xlsx,.xls']"

    # Change file / Remove file buttons
    inject_promo_change_file_btn = "//button[text()='Change file']"
    inject_promo_remove_file_btn = "//button[text()='Remove file']"
    
    # Modal title & close
    injected_history_modal_title = "//h2[text()='Injected history']"
    injected_history_modal_close_btn = "//button[@aria-label='Close']"
    
    
    # Empty state heading
    empty_state_heading = "//h3[text()='No promo codes found']"

    # Empty state message
    empty_state_message = "//p[text()='Create a new promo code to get started.']"
    
    bulk_duplicate_suffix_input = "//label[text() = 'Suffix']/following-sibling::input"