import sys
import os
import subprocess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest

from config import (
    BASE_URL, BROWSER_SLOW_MO, SCREENSHOTS_DIR, BROWSER_HEADLESS,
    APPIUM_SERVER_URL, IOS_BUNDLE_ID, IOS_UDID, IOS_DEVICE_NAME, IOS_PLATFORM_VERSION,
)
from helpers.pdf_report_helper import PDFReportHelper
from flows.web.base_flow import BaseFlow


# ── Prevent macOS sleep while tests are running ────────────────────────────────

@pytest.fixture(autouse=True, scope="session")
def prevent_sleep():
    if sys.platform != "darwin":
        yield
        return
    # caffeinate flags:
    #   -d  prevent display sleep
    #   -i  prevent idle sleep
    #   -s  prevent system sleep (AC power)
    proc = subprocess.Popen(
        ["caffeinate", "-d", "-i", "-s"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    yield
    proc.terminate()
    proc.wait()


# ── Browser launch args (slow_mo) ──────────────────────────────────────────────
# Browser type and headed mode are set via pytest.ini addopts.

@pytest.fixture(scope="session")
def browser_type_launch_args():
    return {"headless": BROWSER_HEADLESS, "slow_mo": BROWSER_SLOW_MO}


# ── Page: maximize window, navigate to BASE_URL, stay open after test ─────────

@pytest.fixture
def page(context):
    pg = context.new_page()
    # open a blank page first so JS can read the real screen dimensions
    pg.goto("about:blank")
    w = pg.evaluate("screen.availWidth")
    h = pg.evaluate("screen.availHeight")
    pg.set_viewport_size({"width": w, "height": h})
    pg.goto(BASE_URL)
    yield pg
    pg.pause()  # browser stays open — close the inspector window when done


# ── iOS driver (Appium) — cross-check admin-panel changes in the native app ─────
# Opt-in: only tests that request `ios_driver` start an Appium session, so the
# rest of the (web-only) suite never needs Appium installed or a simulator running.

@pytest.fixture
def ios_driver():
    # Lazy import: keeps Appium optional for the web-only suite.
    from appium import webdriver
    from appium.options.ios import XCUITestOptions

    options = XCUITestOptions()
    options.set_capability("platformName", "iOS")
    options.set_capability("automationName", "XCUITest")
    options.set_capability("bundleId", IOS_BUNDLE_ID)
    if IOS_UDID:
        options.set_capability("udid", IOS_UDID)
    if IOS_DEVICE_NAME:
        options.set_capability("deviceName", IOS_DEVICE_NAME)
    if IOS_PLATFORM_VERSION:
        options.set_capability("platformVersion", IOS_PLATFORM_VERSION)

    driver = webdriver.Remote(APPIUM_SERVER_URL, options=options)
    try:
        yield driver
    finally:
        driver.quit()


# ── Report hook ────────────────────────────────────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# ── PDF report (opt-in, not a forced cycle) ─────────────────────────────────────
# A test/flow opts in by calling BaseFlow.init_pdf(...) to start a report. Here we
# only render the PDF if such an initial report exists; tests that never init one
# produce no PDF. The report is reset afterwards so the next test starts clean.

@pytest.fixture(autouse=True)
def pdf_lifecycle(request):
    yield
    report = PDFReportHelper.get_instance()
    has_report = bool(
        report._tc_id
        or report._tc_name
        or any(section["steps"] for section in report._sections)
    )
    if not has_report:
        return

    rep    = getattr(request.node, "rep_call", None)
    status = "FAIL" if (rep and rep.failed) else "PASS"

    BaseFlow().generate_pdf(status=status)
    PDFReportHelper.reset()


# ── Screenshot on failure ──────────────────────────────────────────────────────

@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in request.node.name)
        path = os.path.join(SCREENSHOTS_DIR, f"FAIL_{safe}.png")
        page.screenshot(path=path)
