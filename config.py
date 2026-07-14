import os

# ── Web Target ─────────────────────────────────────────────────────────────────
BASE_URL       = "https://admin-dev.getswing.cloud"
ADMIN_EMAIL    = "admin@getswing.app"
ADMIN_PASSWORD = "Dev_swing2000"

# ── Browser ────────────────────────────────────────────────────────────────────
BROWSER_TYPE     = "webkit"   # webkit = Safari engine | chromium | firefox
BROWSER_HEADLESS = False
BROWSER_SLOW_MO  = 500

# ── Reporting ──────────────────────────────────────────────────────────────────
# Master switch for PDF reports. True  → tests that call init_pdf() produce a PDF.
#                                 False → no PDF is generated, whatever the test does.
GENERATE_PDF     = False

# ── iOS cross-check (Appium) ───────────────────────────────────────────────────
# Used only by the native-app cross-check tests (verify in the iOS app what the
# admin panel changed). Requires a running Appium server + a target iOS device
# (a booted simulator OR a real, connected iPhone).
APPIUM_SERVER_URL    = "http://127.0.0.1:4723"

# ── Paths ──────────────────────────────────────────────────────────────────────
ROOT             = os.path.dirname(os.path.abspath(__file__))
DATA_DIR         = os.path.join(ROOT, "Data Files")
EXCEL_FILE       = os.path.join(DATA_DIR, "Test_Data_Admin.xlsx")
PROMO_CODE_EXCEL_FILE = os.path.join(DATA_DIR, "TEST_DATA_PROMO_CODE.xlsx")
SCREENSHOTS_DIR  = os.path.join(ROOT, "screenshots")
REPORT_DIR       = os.path.join(ROOT, "reportPDF")
LOGO_PATH        = os.path.join(DATA_DIR, "photo", "Swing-icon.png")
BULK_INJECT_DATA = os.path.join(DATA_DIR, "User_Bulk_Inject.xlsx")


# ── iOS Device ─────────────────────────────────────────────────────────────────
DEVICE_NAME      = "Ignasss"
UDID             = "00008110-000A4CC80AFBA01E"
PLATFORM_VERSION = "26.3"
BUNDLE_ID        = "app.getswing.dev"

DESIRED_CAPS = {
    "platformName":    "iOS",
    "automationName":  "XCUITest",
    "deviceName":      DEVICE_NAME,
    "udid":            UDID,
    "platformVersion": PLATFORM_VERSION,
    "bundleId":        BUNDLE_ID,
    "noReset":         True,
    "fullReset":       False,
}

