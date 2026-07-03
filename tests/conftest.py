import pytest

from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper
from SWING_ADMIN_PANEL.pages.login_page import LoginPage
from SWING_ADMIN_PANEL.pages.dashboard_page import DashboardPage
from SWING_ADMIN_PANEL.pages.sidemenu_page import SidemenuPage
from SWING_ADMIN_PANEL.pages.swing_pass_page import SwingPassPage
from SWING_ADMIN_PANEL.pages.online_bookings_page import OnlineBookingsPage
from SWING_ADMIN_PANEL.pages.golf_course_page import GolfCoursePage
from SWING_ADMIN_PANEL.pages.tournament_page import TournamentPage
from SWING_ADMIN_PANEL.pages.marketing.side_menu_marketing_page import SideMenuMarketingPage
from SWING_ADMIN_PANEL.pages.marketing.promo_code_list_page import PromoCodeListPage
from SWING_ADMIN_PANEL.pages.marketing.create_a_promo_code_page import CreateAPromoCodePage


# ── Skip reporting ────────────────────────────────────────────────────────────

def pytest_runtest_logreport(report):
    if report.skipped and report.when == "setup":
        reason = report.longrepr[2].strip() if report.longrepr else ""
        print(f"\n  [SKIPPED] {report.nodeid}  →  {reason}")


# ── PDF report ─────────────────────────────────────────────────────────────────

@pytest.fixture
def pdf_report() -> PDFReportHelper:
    return PDFReportHelper.get_instance()


# ── Page objects ───────────────────────────────────────────────────────────────

@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def dashboard(page) -> DashboardPage:
    return DashboardPage(page)


@pytest.fixture
def sidemenu(page) -> SidemenuPage:
    return SidemenuPage(page)


@pytest.fixture
def swing_pass_page(page) -> SwingPassPage:
    return SwingPassPage(page)


@pytest.fixture
def online_bookings_page(page) -> OnlineBookingsPage:
    return OnlineBookingsPage(page)


@pytest.fixture
def golf_course_page(page) -> GolfCoursePage:
    return GolfCoursePage(page)


@pytest.fixture
def tournament_page(page) -> TournamentPage:
    return TournamentPage(page)


@pytest.fixture
def sidemenu_marketing(page) -> SideMenuMarketingPage:
    return SideMenuMarketingPage(page)


@pytest.fixture
def promo_code_list_page(page) -> PromoCodeListPage:
    return PromoCodeListPage(page)


@pytest.fixture
def create_promo_page(page) -> CreateAPromoCodePage:
    return CreateAPromoCodePage(page)
