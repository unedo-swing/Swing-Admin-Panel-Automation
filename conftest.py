import sys
import os
import subprocess
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from SWING_ADMIN_PANEL.config import BASE_URL, BROWSER_SLOW_MO, SCREENSHOTS_DIR, REPORT_DIR, BROWSER_HEADLESS
from SWING_ADMIN_PANEL.helpers.pdf_report_helper import PDFReportHelper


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


# ── Report hook ────────────────────────────────────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# ── PDF lifecycle ──────────────────────────────────────────────────────────────

@pytest.fixture(autouse=True)
def pdf_lifecycle(request):
    PDFReportHelper.reset()
    yield
    rep    = getattr(request.node, "rep_call", None)
    status = "FAIL" if (rep and rep.failed) else "PASS"

    os.makedirs(REPORT_DIR, exist_ok=True)
    helper  = PDFReportHelper.get_instance()
    tc_id   = helper._tc_id
    tc_name = helper._tc_name
    raw     = f"{tc_id} - {tc_name}" if (tc_id and tc_name) else (tc_id or tc_name or request.node.name)
    safe    = "".join(c if c.isalnum() or c in "-_ " else "_" for c in raw).strip()
    ts      = datetime.now().strftime("%Y%m%d_%H%M%S")
    output  = os.path.join(REPORT_DIR, f"{safe}_{ts}.pdf")
    helper.generate(output, overall_status=status)

    if os.path.exists(SCREENSHOTS_DIR):
        for f in os.listdir(SCREENSHOTS_DIR):
            if f.endswith(".png"):
                os.remove(os.path.join(SCREENSHOTS_DIR, f))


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
