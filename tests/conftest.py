import pytest
from pages.web.login.login_page import LoginPage
from pages.web.dashboard.dashboard_page import DashboardPage
from pages.web.dashboard.sidemenu_page import SidemenuPage
from pages.web.marketing.side_menu_marketing_page import SideMenuMarketingPage
from pages.web.marketing.create_a_promo_code_page import CreateAPromoCodePage
from pages.web.marketing.promo_code_list_page import PromoCodeListPage
from pages.web.marketing.featured_promos_page import FeaturedPromosPage


from flows.web.marketing.promo_code_flow import PromoCodeFlow
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow
from flows.web.marketing.featured_promo_flow import FeaturedPromoFlow
# from pages.ios.featured_promos_ios_page import FeaturedPromosIOSPage
# from flows.ios.featured_promo_ios_flow import FeaturedPromoIOSFlow


# ── Skip reporting ────────────────────────────────────────────────────────────

def pytest_runtest_logreport(report):
    if report.skipped and report.when == "setup":
        reason = report.longrepr[2].strip() if report.longrepr else ""
        print(f"\n  [SKIPPED] {report.nodeid}  →  {reason}")



@pytest.fixture
def login_flow(page) -> LoginFlow:
    return LoginFlow(LoginPage(page), DashboardPage(page))


@pytest.fixture
def dashboard_flow(page) -> DashboardFlow:
    return DashboardFlow(DashboardPage(page), LoginPage(page))


@pytest.fixture
def promo_code_flow(page) -> PromoCodeFlow:
    return PromoCodeFlow(
        DashboardPage(page),
        SidemenuPage(page),
        SideMenuMarketingPage(page),
        PromoCodeListPage(page),
        CreateAPromoCodePage(page),
    )

@pytest.fixture
def featured_promo_flow(page) -> FeaturedPromoFlow:
    return FeaturedPromoFlow(
        DashboardPage(page),
        SidemenuPage(page),
        SideMenuMarketingPage(page),
        FeaturedPromosPage(page)
    )


# ── iOS cross-check flow (Appium) ───────────────────────────────────────────────
# Requests `ios_driver` (root conftest), so only cross-check tests spin up Appium.

# @pytest.fixture
# def featured_promo_ios_flow(ios_driver) -> FeaturedPromoIOSFlow:
#     return FeaturedPromoIOSFlow(FeaturedPromosIOSPage(ios_driver))
