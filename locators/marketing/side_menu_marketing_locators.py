class SideMenuMarketingLocators:
    # ── Marketing sidebar navigation ──────────────────────────────────────────────
    marketing_menu_promo_codes          = "//a[.//span[normalize-space(text())='Promo codes']]"
    marketing_menu_promo_code_list      = "//a[@href='/id/marketing/promo'][.//span[normalize-space(text())='Promo code list']]"
    marketing_menu_promo_code_category  = "//a[@href='/id/marketing/promo-category'][.//span[normalize-space(text())='Promo code category']]"
    marketing_menu_campaigns            = "//a[@href='/id/marketing/campaigns'][.//span[normalize-space(text())='Campaigns']]"
    marketing_menu_promotional_banners  = "//a[@href='/id/marketing/banners'][.//span[normalize-space(text())='Promotional Banners']]"
    marketing_menu_affiliate_codes      = "//a[@href='/id/marketing/affiliate-codes'][.//span[normalize-space(text())='Affiliate codes']]"
    marketing_menu_featured_promos      = "//a[@href='/id/marketing/featured-promos'][.//span[normalize-space(text())='Featured promos']]"
    marketing_menu_go_show_form         = "//a[@href='/id/marketing/go-show-form'][.//span[normalize-space(text())='Go-show form']]"
    marketing_menu_notification         = "//a[@href='/id/marketing/notification'][.//span[normalize-space(text())='Notification']]"
    marketing_menu_post_payment_upsell  = "//a[@href='/id/marketing/upsell'][.//span[normalize-space(text())='Post-payment upsell']]"

    # ── Active menu item ──────────────────────────────────────────────────────────
    marketing_menu_active               = "//a[contains(@class,'active') and contains(@class,'text-indigo-600')]"