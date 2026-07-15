import pytest
from pages.web.login.login_page import LoginPage
from pages.web.dashboard.dashboard_page import DashboardPage
from pages.web.dashboard.sidemenu_page import SidemenuPage
from pages.web.marketing.side_menu_marketing_page import SideMenuMarketingPage
from pages.web.marketing.create_a_promo_code_page import CreateAPromoCodePage
from pages.web.marketing.promo_code_list_page import PromoCodeListPage
from pages.web.marketing.featured_promos_page import FeaturedPromosPage
from pages.web.golf_course.golf_course_page import GolfCoursePage
from pages.web.golf_course.unavailability_list_page import UnavailabilityListPage
from pages.web.golf_course.create_new_golf_course_page import CreateNewGolfCoursePage
from pages.ios.featured_promos.featured_promos_page import FeaturedPromosPage as iosFeaturedPromosPage
from pages.ios.home_page.home_page import HomePage as iosHomePage
from pages.ios.tee_time.book_explore_page import BookExplorePage as iosBookExplorePage
from pages.ios.tee_time.search_tee_time_page import SearchTeeTimePage as iosSearchTeeTimePage
from pages.ios.tee_time.golf_course_details_page import GolfCourseDetailsPage as iosGolfCourseDetailsPage
from pages.ios.driving_range.driving_range_details_page import DrivingRangeDetailsPage as iosDrivingRangeDetailsPage
from pages.ios.driving_range.book_explore_page import BookExplorePage as iosBookExplorePageDrivingRange
from pages.ios.driving_range.search_driving_range_page import SearchDrivingRangePage as iosSearchDrivingRangePage


from flows.web.marketing.promo_code_flow import PromoCodeFlow
from flows.web.login.login_flow import LoginFlow
from flows.web.dashboard.dashboard_flow import DashboardFlow
from flows.web.marketing.featured_promo_flow import FeaturedPromoFlow
from flows.web.golf_course.golf_course_flow import GolfCourseFlow
from flows.ios.driving_range.driving_range_flow import DrivingRangeFlow
from flows.ios.featured_promos.featured_promos_flow import FeaturedPromosFlow as iosFeaturedPromosFlow
from flows.ios.tee_time.tee_time_flow import TeeTimeFlow as iosTeeTimeFlow

from helpers.excel_helper import ExcelHelper
from config import PROMO_CODE_EXCEL_FILE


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

@pytest.fixture
def golf_course_flow(page) -> GolfCourseFlow:
    return GolfCourseFlow(
        DashboardPage(page),
        SidemenuPage(page),
        GolfCoursePage(page),
        UnavailabilityListPage(page),
        CreateNewGolfCoursePage(page),
        ExcelHelper(PROMO_CODE_EXCEL_FILE),
    )


# ── iOS cross-check flow (Appium) ───────────────────────────────────────────────
# Requests `ios_driver` (root conftest), so only cross-check tests spin up Appium.

@pytest.fixture
def ios_featured_promo_flow(ios_driver) -> iosFeaturedPromosFlow:
    return iosFeaturedPromosFlow(iosFeaturedPromosPage(ios_driver))

@pytest.fixture
def ios_tee_time_flow(ios_driver) -> iosTeeTimeFlow:
    return iosTeeTimeFlow(
        iosHomePage(ios_driver),
        iosBookExplorePage(ios_driver),
        iosSearchTeeTimePage(ios_driver),
        iosGolfCourseDetailsPage(ios_driver),
    )

@pytest.fixture
def driving_range_flow(ios_driver) -> DrivingRangeFlow:
    return DrivingRangeFlow(
        iosHomePage(ios_driver),
        iosBookExplorePageDrivingRange(ios_driver),
        iosSearchDrivingRangePage(ios_driver),
        iosDrivingRangeDetailsPage(ios_driver)
    )
