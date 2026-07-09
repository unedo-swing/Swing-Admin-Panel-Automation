import time

import pytest

from flows.login.login_flow import LoginFlow
from flows.marketing.featured_promo_flow import FeaturedPromoFlow
from flows.ios.featured_promo_ios_flow import FeaturedPromoIOSFlow


# Skeleton cross-check: create/arrange a featured promo on the WEB admin panel,
# then verify it shows in the NATIVE iOS app. Skipped until the iOS locators are
# filled in and an Appium server + simulator are available.
#
# Prerequisites to un-skip:
#   1. pip install -r requirements.txt   (adds Appium-Python-Client)
#   2. appium server running             (`appium`)
#   3. a booted iOS simulator on the SAME dev backend as admin-dev
#   4. real accessibility ids in locators/ios/featured_promos_ios_locators.py
#   5. config IOS_BUNDLE_ID / IOS_UDID set

@pytest.mark.skip(reason="iOS cross-check skeleton — needs Appium + real iOS locators")
class TestFeaturedPromoCrossCheck:

    def test_web_creates_then_ios_verifies(
        self,
        login_flow: LoginFlow,
        featured_promo_flow: FeaturedPromoFlow,       # web (Playwright)
        featured_promo_ios_flow: FeaturedPromoIOSFlow,  # iOS (Appium)
    ):
        promo_name = f"QA Featured {int(time.time())}"

        # ── WEB: arrange the featured promo via the admin UI ──
        login_flow.login_admin_panel()
        # TODO: call the web featured-promo flow to create/feature `promo_name`.
        #       (open_menu_featured_promo / set_featured_promo_* per your web flow)

        # ── iOS: verify it appears in the native app ──
        featured_promo_ios_flow.login_and_open_featured()   # add creds if no persisted session
        featured_promo_ios_flow.verify_promo_visible(promo_name)  # refresh + retry inside
