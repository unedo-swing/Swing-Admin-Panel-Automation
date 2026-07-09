class SidemenuLocators:

    # ── Menu links ─────────────────────────────────────────────────────────────
    # Pattern: <a> that has a descendant <span> whose trimmed text matches.
    # Using the <a> as the clickable target keeps the XPath stable even if
    # the icon img or "New" badge span changes.

    menu_dashboard          = "//a[.//span[normalize-space(text())='Dashboard']]"
    menu_online_bookings    = "//a[.//span[normalize-space(text())='Online bookings']]"
    menu_golf_courses       = "//a[.//span[normalize-space(text())='Golf courses']]"
    menu_tournaments        = "//a[.//span[normalize-space(text())='Tournaments']]"
    menu_swing_pass         = "//a[.//span[normalize-space(text())='Swing Pass']]"
    menu_swing_credits      = "//a[.//span[normalize-space(text())='Swing Credits']]"
    menu_published_rates    = "//a[.//span[normalize-space(text())='Published rates & quotas']]"
    menu_players            = "//a[.//span[normalize-space(text())='Players']]"
    menu_marketing          = "//a[.//span[normalize-space(text())='Marketing']]"
    menu_access_management  = "//a[.//span[normalize-space(text())='Access management']]"

    # ── Active state ───────────────────────────────────────────────────────────
    # Active menu item renders its text span with text-indigo-600; inactive = text-[#8F90A6].
    # Use the text span of the currently active link to read which page is selected.
    span_active_menu        = "//span[contains(@class,'text-indigo-600') and contains(@class,'font-semibold')]"

    # ── "New" badge ────────────────────────────────────────────────────────────
    # Badge that appears on Tournaments, Swing Pass, Swing Credits
    # Anchored to the parent <a> so you can assert which menu items carry it
    badge_new_on_menu       = "//a[.//span[normalize-space(text())='%s']]//span[normalize-space(text())='New']"
