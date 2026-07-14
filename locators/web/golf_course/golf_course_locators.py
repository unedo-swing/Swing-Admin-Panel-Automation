class GolfCourseLocators:
    # Page heading (verify)
    golf_courses_page_title = "//p[text()='Golf Courses']"

    # Toolbar (fill/click)
    golf_courses_search_input = "//input[@placeholder='Search...']"
    unavailability_schedule_btn = "//button[contains(., 'Unavailability schedule')]"
    add_new_golf_course_btn = "//button[text()='Add new golf course']"

    # Table headers (verify)
    table_header_by_text = "//table//thead//th[text()='%s']"
    # usage: table_header_by_text % "Golf course name"
    
    # Full row by course name
    golf_course_row_by_name = "//table//tbody/tr[td//p[text()='%s']]"
    # usage: golf_course_row_by_name % "Golf Weekend"

    # Course name cell (verify)
    golf_course_name_by_name = "//p[text()='%s']"
    # usage: golf_course_name_by_name % "Golf Weekend"

    # URL/slug cell for a course, by course name
    golf_course_url_by_name = "//table//tbody/tr[td//p[text()='%s']]/td[3]"
    # usage: golf_course_url_by_name % "Golf Weekend"

    # Online status badge, by course name (verify text/visible)
    golf_course_status_by_name = "//table//tbody/tr[td//p[text()='%s']]//span[contains(@class,'rounded-full')]"
    # usage: golf_course_status_by_name % "Golf Weekend"

    # 3-dot action menu trigger, by course name (click)
    golf_course_action_menu_by_name = "//table//tbody/tr[td//p[text()='%s']]//label[@tabindex='0']"
    # usage: golf_course_action_menu_by_name % "Golf Weekend"

    # "Modify golf course" action item, by course name (click)
    golf_course_modify_btn_by_name = "//table//tbody/tr[td//p[text()='%s']]//div[contains(., 'Modify golf course')]"
    # usage: golf_course_modify_btn_by_name % "Golf Weekend"
    
    golf_course_row_by_index = "//table//tbody/tr[%s]"
    # usage: golf_course_row_by_index % "1"

    golf_course_action_menu_by_index = "(//table//tbody/tr[%s])//label[@tabindex='0']"
    # usage: golf_course_action_menu_by_index % "1"
    
    golf_courses_pagination_prev_btn = "//a[@aria-label='Previous page']"
    golf_courses_pagination_next_btn = "//a[@aria-label='Next page']"
    golf_courses_pagination_page_by_number = "//a[@aria-label='Page %s']"
    golf_courses_rows_per_page_input = "//input[@type='number' and @max='500']"
    
    see_unavailability_list_btn = "//p[text()='See unavailability list']"
    set_new_unavailability_btn = "//p[text()='Set new unavailability']"
    see_affected_bookings_btn = "//p[text()='See affected bookings']"
    
    finish_save_golf_course_btn = "//button[text() = 'Finish & save golf course']"
    
    