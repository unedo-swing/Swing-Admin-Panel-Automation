class TournamentLocators:
    # ── Tournament sidebar menu ───────────────────────────────────────────────────
    tournament_menu_tournament_list     = "//li[.//div[normalize-space(text())='Tournament list']]"
    tournament_menu_registration_list   = "//li[.//div[normalize-space(text())='Registration list']]"
    tournament_menu_sponsors            = "//li[.//div[contains(normalize-space(text()),'Sponsors') and not(normalize-space(text())='Sponsors list') and not(normalize-space(text())='Sponsors request')]]"
    tournament_menu_sponsors_list       = "//li[normalize-space(text())='Sponsors list']"
    tournament_menu_sponsors_request    = "//li[normalize-space(text())='Sponsors request']"
    tournament_menu_tournament_request  = "//li[.//div[normalize-space(text())='Tournament request']]"

    # ── Active menu item ──────────────────────────────────────────────────────────
    tournament_menu_active              = "//li[contains(@class,'bg-[#F2F2F5]')]//div[contains(@class,'text-[#5C00E6]')]"
    
    
    # ── Tournament list page ──────────────────────────────────────────────────────
    tournament_search_input             = "//input[@placeholder='Find tournament']"
    tournament_status_filter_btn        = "//button[.//p[normalize-space(text())='All status']]"
    tournament_create_btn               = "//button[normalize-space(text())='Create new tournament']"
    tournament_empty_state              = "//p[normalize-space(text())=\"You don't have any tournaments created yet\"]"

    # ── Table headers ─────────────────────────────────────────────────────────────
    th_tournament_name                  = "//th[normalize-space(text())='Tournament name']"
    th_tournament_date                  = "//th[normalize-space(text())='Tournament date']"
    th_tournament_status                = "//th[normalize-space(text())='Status']"
    th_no_of_registrations              = "//th[normalize-space(text())='No. of registrations']"
    th_tournament_link                  = "//th[normalize-space(text())='Tournament link']"
    th_share_report                     = "//th[normalize-space(text())='Share report']"

    # ── Table — all rows ──────────────────────────────────────────────────────────
    tournament_tbl_all_rows             = "//tbody/tr"

    # ── Table — row by tournament name ───────────────────────────────────────────
    tournament_tbl_row_by_name          = "//td[.//p[normalize-space(text())='%s']]/ancestor::tr[1]"

    # ── Column 1 — tournament name ────────────────────────────────────────────────
    tournament_tbl_col_name             = "//td[.//p[normalize-space(text())='%s']]//p[normalize-space(text())='%s']"

    # ── Column 2 — tournament date ────────────────────────────────────────────────
    tournament_tbl_col_date             = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[1][normalize-space(text())='%s']"

    # ── Column 3 — status badge ───────────────────────────────────────────────────
    tournament_tbl_col_status           = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[2]//div[normalize-space(text())='%s']"
    tournament_tbl_col_status_open      = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[2]//div[normalize-space(text())='OPEN']"
    tournament_tbl_col_status_ongoing   = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[2]//div[normalize-space(text())='ONGOING']"
    tournament_tbl_col_status_finished  = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[2]//div[normalize-space(text())='FINISHED']"

    # ── Column 4 — no. of registrations ──────────────────────────────────────────
    tournament_tbl_col_registrations    = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[3][normalize-space(text())='%s']"

    # ── Column 5 — tournament link ────────────────────────────────────────────────
    tournament_tbl_col_link             = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[4]//p"

    # ── Column 6 — share ─────────────────────────────────────────────────────────
    tournament_tbl_col_share            = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[5][normalize-space(text())='Share']"

    # ── Column 7 — action dropdown ───────────────────────────────────────────────
    tournament_tbl_col_action_dropdown  = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[6]//label"
    tournament_tbl_action_report        = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[6]//div[contains(normalize-space(text()),'Tournament report')]"
    tournament_tbl_action_edit          = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[6]//div[contains(normalize-space(text()),'Edit tournament')]"
    tournament_tbl_action_view          = "//td[.//p[normalize-space(text())='%s']]/following-sibling::td[6]//div[contains(normalize-space(text()),'View tournament')]"
    
    
    # ── Tournament status filter dropdown ─────────────────────────────────────────
    tournament_filter_all_status        = "//input[@id='all' and @type='radio']"
    tournament_filter_all_status_label  = "//label[@for='all' and normalize-space(text())='All status']"
    tournament_filter_open              = "//input[@id='open' and @type='radio']"
    tournament_filter_open_label        = "//label[@for='open' and normalize-space(text())='Open']"
    tournament_filter_closed            = "//input[@id='close' and @type='radio']"
    tournament_filter_closed_label      = "//label[@for='close' and normalize-space(text())='Closed']"
    tournament_filter_finished          = "//input[@id='finish' and @type='radio']"
    tournament_filter_finished_label    = "//label[@for='finish' and normalize-space(text())='Finished']"
    tournament_filter_draft             = "//input[@id='draft' and @type='radio']"
    tournament_filter_draft_label       = "//label[@for='draft' and normalize-space(text())='Draft']"
    
    
    # ── Create new tournament header ──────────────────────────────────────────────
    # The create page renders no title text; the name input is its stable anchor.
    create_tournament_title             = "//input[@placeholder='Enter tournament name' and @type='text']"
    create_tournament_close_btn         = "//div[contains(@class,'absolute left-0 cursor-pointer')]//img"
    create_tournament_save_draft_btn    = "//button[normalize-space(text())='Save as a draft']"
    create_tournament_save_publish_btn  = "//button[normalize-space(text())='Save & publish tournament']"
    
    
    # ── Create tournament sidebar menu ────────────────────────────────────────────
    create_tournament_menu_details      = "//li[.//div[normalize-space(text())='Tournament details']]"
    create_tournament_menu_organizer    = "//li[.//div[normalize-space(text())='Organizer & sponsors']]"
    create_tournament_menu_questions    = "//li[.//div[normalize-space(text())='Question list']]"
    create_tournament_menu_pricing      = "//li[.//div[normalize-space(text())='Pricing & slots']]"

    # ── Active menu item ──────────────────────────────────────────────────────────
    create_tournament_menu_active       = "//li[contains(@class,'bg-[#F2F2F5]')]//div[contains(@class,'text-[#5C00E6]')]"


    # ── Tournament information section ────────────────────────────────────────────
    tournament_info_title               = "//p[normalize-space(text())='Tournament information']"

    # ── Tournament name ───────────────────────────────────────────────────────────
    tournament_name_label               = "//label[contains(normalize-space(.),'Tournament name')]"
    tournament_name_input               = "//input[@placeholder='Enter tournament name' and @type='text']"

    # ── Venue name ────────────────────────────────────────────────────────────────
    tournament_venue_name_label         = "//label[contains(normalize-space(.),'Venue name')]"
    tournament_venue_name_input         = "//input[@placeholder='Enter location name' and @type='text']"

    # ── Venue location ────────────────────────────────────────────────────────────
    tournament_venue_location_label     = "//label[contains(normalize-space(.),'Venue location')]"
    tournament_venue_location_value     = "//p[normalize-space(text())='No location']"
    tournament_venue_add_location_btn   = "//label[contains(normalize-space(.),'Venue location')]/following-sibling::*/following-sibling::button[normalize-space(text())='Add location']"

    # ── Tournament date ───────────────────────────────────────────────────────────
    tournament_date_label               = "//label[contains(normalize-space(.),'Tournament date')]"
    tournament_date_input               = "//label[contains(normalize-space(.),'Tournament date')]/following-sibling::div//input[@type='date']"

    # ── Starting time & type ──────────────────────────────────────────────────────
    tournament_starting_time_label      = "//label[normalize-space(text())='Starting time']"
    tournament_starting_time_input      = "//label[normalize-space(text())='Starting time']/following-sibling::div//input[@type='time']"
    tournament_starting_type_label      = "//p[normalize-space(text())='Starting type']"
    tournament_starting_type_select     = "//input[@id='react-select-2-input']"
    tournament_starting_type_placeholder = "//div[@id='react-select-2-placeholder' and normalize-space(text())='Select starting type']"

    # ── Registration deadline ─────────────────────────────────────────────────────
    tournament_reg_deadline_date_label  = "//label[normalize-space(text())='Registration deadline date']"
    tournament_reg_deadline_date_input  = "//label[normalize-space(text())='Registration deadline date']/following-sibling::div//input[@type='date']"
    tournament_reg_deadline_time_label  = "//label[normalize-space(text())='Registration deadline time']"
    tournament_reg_deadline_time_input  = "//label[normalize-space(text())='Registration deadline time']/following-sibling::div//input[@type='time']"

    # ── Tournament finish ─────────────────────────────────────────────────────────
    tournament_finish_date_label        = "//label[normalize-space(text())='Tournament finish date']"
    tournament_finish_date_input        = "//label[normalize-space(text())='Tournament finish date']/following-sibling::div//input[@type='date']"
    tournament_finish_time_label        = "//label[normalize-space(text())='Tournament finish time']"
    tournament_finish_time_input        = "//label[normalize-space(text())='Tournament finish time']/following-sibling::div//input[@type='time']"

    # ── Starting type dropdown options ────────────────────────────────────────────
    tournament_starting_type_option         = "//div[@role='option' and normalize-space(text())='%s']"
    tournament_starting_type_option_shotgun = "//div[@role='option' and normalize-space(text())='Shotgun']"
    tournament_starting_type_option_semi    = "//div[@role='option' and normalize-space(text())='Semi-shotgun']"

    # ── Tournament photos section ─────────────────────────────────────────────────
    tournament_photos_title             = "//p[normalize-space(text())='Tournament photos']"
    tournament_photos_subtitle          = "//p[normalize-space(text())='Upload up to 10 photos to showcase your course. Each image with size up to 5MB.']"

    # ── Cover photo ───────────────────────────────────────────────────────────────
    tournament_cover_photo_label        = "//label[contains(normalize-space(.),'Tournament cover photo')]"
    tournament_cover_photo_desc         = "//p[normalize-space(text())=\"Your cover photo is a player's first impression of your tournament\"]"
    tournament_cover_photo_change_btn   = "//label[@for='tour_photo' and contains(normalize-space(text()),'Change photo')]"
    tournament_cover_photo_input        = "//input[@type='file' and @id='tour_photo']"

    # ── All photos section ────────────────────────────────────────────────────────
    tournament_all_photos_label         = "//label[normalize-space(text())='All photos']"
    tournament_all_photos_desc          = "//p[normalize-space(text())='Upload the rest of the photos to really showcase your tournament']"

    # ── Photo upload slots by index (0-8) ─────────────────────────────────────────
    tournament_photo_upload_label       = "//label[@for='%s' and contains(@class,'flex')]"
    tournament_photo_upload_input       = "//input[@type='file' and @id='%s' and not(@id='tour_photo')]"
    tournament_photo_upload_text        = "//label[@for='%s' and contains(@class,'flex')]//p[contains(normalize-space(text()),'Upload photo')]"


    # ── Flight arrangement section ────────────────────────────────────────────────
    flight_arrangement_title            = "//p[normalize-space(text())='Flight arrangement']"
    flight_number_of_flights_label      = "//label[normalize-space(text())='Number of flights']"
    flight_number_of_flights_input      = "//label[normalize-space(text())='Number of flights']/following-sibling::div//input[@type='number']"

    # ── Allow players to see flight arrangement ───────────────────────────────────
    flight_see_arrangement_label        = "//label[normalize-space(text())='Allow players to see flight arrangement']"
    flight_see_arrangement_desc         = "//p[normalize-space(text())='When toggled on, registered players can see flight arrangement on registration details']"
    flight_see_arrangement_toggle       = "//label[normalize-space(text())='Allow players to see flight arrangement']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Allow players to select flight ────────────────────────────────────────────
    flight_select_flight_label          = "//label[normalize-space(text())='Allow players to select flight']"
    flight_select_flight_desc           = "//p[normalize-space(text())='When toggled on, players can select their flight when registering']"
    flight_select_flight_toggle         = "//label[normalize-space(text())='Allow players to select flight']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"


    # ── More tournament settings section ─────────────────────────────────────────
    more_tournament_settings_title      = "//p[normalize-space(text())='More Tournament Settings']"

    # ── Show tournament on app ────────────────────────────────────────────────────
    tournament_show_on_app_label        = "//label[normalize-space(text())='Show tournament on app']"
    tournament_show_on_app_desc         = "//p[normalize-space(text())='When toggled on, this tournament will be available on the app and for public to register.']"
    tournament_show_on_app_toggle       = "//label[normalize-space(text())='Show tournament on app']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Enable check-in system ────────────────────────────────────────────────────
    tournament_checkin_label            = "//label[normalize-space(text())='Enable check-in system']"
    tournament_checkin_desc             = "//p[normalize-space(text())='When toggled on, QR codes will be enabled on registration details to check-in upon arrival.']"
    tournament_checkin_toggle           = "//label[normalize-space(text())='Enable check-in system']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Enable scoring & leaderboard ──────────────────────────────────────────────
    tournament_scoring_label            = "//label[normalize-space(text())='Enable scoring & leaderboard']"
    tournament_scoring_desc             = "//p[normalize-space(text())=\"When toggled on, this tournament will be able to enter and present players' scores and leaderboard.\"]"
    tournament_scoring_toggle           = "//label[normalize-space(text())='Enable scoring & leaderboard']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"


    # ── Additional information section ────────────────────────────────────────────
    additional_info_title               = "//p[normalize-space(text())='Additional information']"

    # ── Tournament & event rundown ────────────────────────────────────────────────
    tournament_rundown_label            = "//label[normalize-space(text())='Tournament & event rundown']"
    tournament_rundown_editor           = "//div[@data-placeholder='Enter tournament & event rundown']"

    # ── Terms & conditions ────────────────────────────────────────────────────────
    tournament_terms_label              = "//label[normalize-space(text())='Terms & conditions']"
    tournament_terms_editor             = "//div[@data-placeholder='Enter terms & conditions']"

    # ── Sponsors & supports list section ─────────────────────────────────────────
    sponsors_list_title                 = "//p[normalize-space(text())='Sponsors & supports list']"
    sponsors_select_btn                 = "//button[normalize-space(text())='Select sponsors']"
    sponsors_add_new_btn                = "//button[normalize-space(text())='Add new sponsor']"


    # ── Organizer information section ─────────────────────────────────────────────
    organizer_info_title                = "//p[normalize-space(text())='Organizer information']"

    # ── Organizer name ────────────────────────────────────────────────────────────
    organizer_name_label                = "//label[contains(normalize-space(.),'Organizer name')]"
    organizer_name_input                = "//input[@placeholder='Enter organizer name' and @type='text']"

    # ── Organizer information editor ──────────────────────────────────────────────
    organizer_info_label                = "//label[normalize-space(text())='Organizer information']"
    organizer_info_editor               = "//div[@data-placeholder='Enter organizer information']"

    # ── Organizer logo ────────────────────────────────────────────────────────────
    organizer_logo_label                = "//label[contains(normalize-space(.),'Organizer logo')]"
    organizer_logo_change_btn           = "//label[@for='organizer_photo' and contains(normalize-space(text()),'Change photo')]"
    organizer_logo_input                = "//input[@type='file' and @id='organizer_photo']"

    # ── Call-to-actions ───────────────────────────────────────────────────────────
    organizer_cta_label                 = "//label[normalize-space(text())='Call-to-actions']"
    organizer_cta_label_input           = "//input[@name='label' and @placeholder='Enter CTA']"
    organizer_cta_url_input             = "//input[@name='value' and @placeholder='Enter URL']"
    organizer_cta_label_input_nth       = "(//input[@name='label' and @placeholder='Enter CTA'])[%s]"
    organizer_cta_url_input_nth         = "(//input[@name='value' and @placeholder='Enter URL'])[%s]"
    organizer_cta_delete_btn            = "//input[@name='label' and @placeholder='Enter CTA']/ancestor::div[contains(@class,'flex items-center justify-between')]//div[contains(@class,'cursor-pointer')]"
    organizer_cta_delete_btn_nth        = "(//input[@name='label' and @placeholder='Enter CTA']/ancestor::div[contains(@class,'flex items-center justify-between')]//div[contains(@class,'cursor-pointer')])[%s]"
    organizer_cta_add_btn               = "//p[normalize-space(text())='Add another CTA']"


    # ── Select sponsors modal ─────────────────────────────────────────────────────
    select_sponsors_modal_title         = "//p[normalize-space(text())='Select sponsors']"
    select_sponsors_modal_close_btn     = "//div[contains(@class,'flex w-full items-center justify-between')]//img[@alt='']"
    select_sponsors_search_input        = "//input[@placeholder='Search sponsor name']"

    # ── Sponsor list item — by name ───────────────────────────────────────────────
    select_sponsors_item_checkbox       = "//label[normalize-space(text())='%s']/preceding-sibling::input[@type='checkbox']"
    select_sponsors_item_label          = "//label[normalize-space(text())='%s' and contains(@class,'pl-4')]"

    # ── Footer buttons ────────────────────────────────────────────────────────────
    select_sponsors_cancel_btn          = "//button[normalize-space(text())='Cancel']"
    select_sponsors_save_btn            = "//button[normalize-space(text())='Save sponsor']"


    # ── Add new sponsor modal ─────────────────────────────────────────────────────
    add_sponsor_modal_title             = "//p[normalize-space(text())='Add new sponsor ']"
    add_sponsor_modal_close_btn         = "//div[contains(@class,'flex w-full items-center justify-between')]//img[@alt='']"

    # ── Sponsor information ───────────────────────────────────────────────────────
    add_sponsor_info_title              = "//p[normalize-space(text())='Sponsor information']"
    add_sponsor_name_label              = "//label[normalize-space(text())='Sponsor name']"
    add_sponsor_name_input              = "//input[@placeholder='Enter sponsor name' and @type='text']"
    add_sponsor_link_label              = "//label[normalize-space(text())='Sponsor link']"
    add_sponsor_link_input              = "//input[@placeholder='Enter URL' and @type='text']"
    add_sponsor_logo_label              = "//p[normalize-space(text())='Sponsor logo']"
    add_sponsor_logo_upload_label       = "//label[@for='logo']"
    add_sponsor_logo_input              = "//input[@type='file' and @id='logo']"

    # ── Footer buttons ────────────────────────────────────────────────────────────
    add_sponsor_cancel_btn              = "//button[normalize-space(text())='Cancel']"
    add_sponsor_save_btn                = "//button[normalize-space(text())='Save sponsor']"


    # ── Built-in questions section ────────────────────────────────────────────────
    builtin_questions_title             = "//p[normalize-space(text())='Built-in questions']"
    builtin_questions_subtitle          = "//p[normalize-space(text())=\"Questions that Swing players don't have to answer, but have to answered by players added manually\"]"

    # ── Ask gender ────────────────────────────────────────────────────────────────
    builtin_ask_gender_label            = "//label[normalize-space(text())='Ask gender']"
    builtin_ask_gender_desc             = "//p[normalize-space(text())='When enabled, players added manually have to select gender']"
    builtin_ask_gender_toggle           = "//label[normalize-space(text())='Ask gender']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Ask birthdate ─────────────────────────────────────────────────────────────
    builtin_ask_birthdate_label         = "//label[normalize-space(text())='Ask birthdate']"
    builtin_ask_birthdate_desc          = "//p[normalize-space(text())='When enabled, players added manually have to select their birth date']"
    builtin_ask_birthdate_toggle        = "//label[normalize-space(text())='Ask birthdate']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Ask golf experience ───────────────────────────────────────────────────────
    builtin_ask_golf_exp_label          = "//label[normalize-space(text())='Ask golf experience']"
    builtin_ask_golf_exp_desc           = "//p[normalize-space(text())='When enabled, players added manually have to select golf experience']"
    builtin_ask_golf_exp_toggle         = "//label[normalize-space(text())='Ask golf experience']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Ask player category ───────────────────────────────────────────────────────
    builtin_ask_player_category_label   = "//label[normalize-space(text())='Ask player category']"
    builtin_ask_player_category_desc    = "//p[contains(normalize-space(text()),'When enabled, players will have to select the category')]"
    builtin_ask_player_category_toggle  = "//label[normalize-space(text())='Ask player category']/ancestor::div[contains(@class,'flex items-center justify-between')]//input[@type='checkbox']"

    # ── Player category input rows ────────────────────────────────────────────────
    builtin_category_input              = "//input[@placeholder='Enter category name' and @type='text']"
    builtin_category_input_nth          = "(//input[@placeholder='Enter category name' and @type='text'])[%s]"
    builtin_category_delete_btn         = "//input[@placeholder='Enter category name']/ancestor::div[contains(@class,'mb-3 flex items-center')]//div[contains(@class,'cursor-pointer')]"
    builtin_category_delete_btn_nth     = "(//input[@placeholder='Enter category name']/ancestor::div[contains(@class,'mb-3 flex items-center')]//div[contains(@class,'cursor-pointer')])[%s]"
    builtin_category_drag_btn           = "//input[@placeholder='Enter category name']/ancestor::div[contains(@class,'mb-3 flex items-center')]//div[contains(@class,'cursor-move')]"
    builtin_category_add_btn            = "//div[normalize-space(text())='Add another category' or contains(normalize-space(text()),'Add another category')]"


    # ── Custom questions section ──────────────────────────────────────────────────
    custom_questions_title              = "//p[normalize-space(text())='Custom questions']"
    custom_questions_subtitle           = "//p[normalize-space(text())='Additional questions that can be asked outside the built-in questions and can be answered by Swing player as well']"

    # ── Question type select ──────────────────────────────────────────────────────
    custom_question_type_select         = "//input[@id='react-select-3-input']"
    custom_question_type_selected_value = "//input[@id='react-select-3-input']/ancestor::div[contains(@class,'css-hlgwow')]//div[contains(@class,'singleValue') and normalize-space(text())='%s']"

    # ── Required toggle ───────────────────────────────────────────────────────────
    custom_question_required_toggle     = "//p[normalize-space(text())='Required']/preceding-sibling::input[@type='checkbox']"
    custom_question_required_label      = "//p[normalize-space(text())='Required']"

    # ── Delete question ───────────────────────────────────────────────────────────
    custom_question_delete_btn          = "//p[normalize-space(text())='Delete question']"

    # ── Move up / move down ───────────────────────────────────────────────────────
    custom_question_move_up_btn         = "(//div[contains(@class,'cursor-not-allowed') or contains(@class,'cursor-pointer')]//img[contains(@src,'ic-arrow-up-thin')])[1]"
    custom_question_move_down_btn       = "(//div[contains(@class,'cursor-not-allowed') or contains(@class,'cursor-pointer')]//img[contains(@src,'ic-arrow-down-thin')])[1]"

    # ── Question input ────────────────────────────────────────────────────────────
    custom_question_input               = "//input[@placeholder='Enter question' and @type='text']"

    # ── Add image to question ─────────────────────────────────────────────────────
    custom_question_add_image_btn       = "//label[@for='question-3-img']"
    custom_question_image_input         = "//input[@type='file' and @id='question-3-img']"

    # ── Add question button ───────────────────────────────────────────────────────
    custom_question_add_btn             = "//button[normalize-space(text())='Add question']"


    # ── Open slots section ────────────────────────────────────────────────────────
    open_slots_title                    = "//p[normalize-space(text())='Open slots']"
    open_slots_label                    = "//label[normalize-space(text())='Open players slot']"
    open_slots_input                    = "//input[@placeholder='Enter player amount' and @type='number']"

    # ── Price information section ─────────────────────────────────────────────────
    price_info_title                    = "//p[normalize-space(text())='Price information']"
    price_settings_label                = "//p[normalize-space(text())='Price settings']"
    price_settings_select               = "//input[@id='react-select-4-input']"
    price_settings_selected_value       = "//input[@id='react-select-4-input']/ancestor::div[contains(@class,'css-hlgwow')]//div[contains(@class,'singleValue') and normalize-space(text())='%s']"
    price_settings_info_text            = "//p[normalize-space(text())='Tournament only has one price and is the same for all players']"

    # ── Tournament registration price ─────────────────────────────────────────────
    tournament_reg_price_label          = "//label[normalize-space(text())='Tournament registration price']"
    tournament_reg_price_input          = "//input[@placeholder='Enter amount' and @type='number']"
