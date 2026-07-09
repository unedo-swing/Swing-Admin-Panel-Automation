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
GENERATE_PDF     = True

# ── iOS cross-check (Appium) ───────────────────────────────────────────────────
# Used only by the native-app cross-check tests (verify in the iOS app what the
# admin panel changed). Requires a running Appium server + booted simulator.
APPIUM_SERVER_URL    = "http://127.0.0.1:4723"
IOS_BUNDLE_ID        = "cloud.getswing.app"   # TODO: real bundle id of the dev build
IOS_UDID             = ""                       # TODO: `xcrun simctl list devices` → booted udid
IOS_DEVICE_NAME      = "iPhone 15"             # TODO: match your simulator
IOS_PLATFORM_VERSION = ""                       # TODO: e.g. "17.5" (blank = let Appium pick)

# ── Paths ──────────────────────────────────────────────────────────────────────
ROOT             = os.path.dirname(os.path.abspath(__file__))
DATA_DIR         = os.path.join(ROOT, "Data Files")
EXCEL_FILE       = os.path.join(DATA_DIR, "Test_Data_Admin.xlsx")
PROMO_CODE_EXCEL_FILE = os.path.join(DATA_DIR, "TEST_DATA_PROMO_CODE.xlsx")
SCREENSHOTS_DIR  = os.path.join(ROOT, "screenshots")
REPORT_DIR       = os.path.join(ROOT, "reportPDF")
LOGO_PATH        = os.path.join(DATA_DIR, "photo", "Swing-icon.png")
BULK_INJECT_DATA = os.path.join(DATA_DIR, "User_Bulk_Inject.xlsx")
