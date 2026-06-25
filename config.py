import os

# ── Web Target ─────────────────────────────────────────────────────────────────
BASE_URL       = "https://admin-dev.getswing.cloud"
ADMIN_EMAIL    = "admin@getswing.app"
ADMIN_PASSWORD = "Dev_swing2000"

# ── Browser ────────────────────────────────────────────────────────────────────
BROWSER_TYPE     = "webkit"   # webkit = Safari engine | chromium | firefox
BROWSER_HEADLESS = False
BROWSER_SLOW_MO  = 500

# ── Paths ──────────────────────────────────────────────────────────────────────
ROOT             = os.path.dirname(os.path.abspath(__file__))
DATA_DIR         = os.path.join(ROOT, "Data Files")
EXCEL_FILE       = os.path.join(DATA_DIR, "Test_Data_Admin.xlsx")
SCREENSHOTS_DIR  = os.path.join(ROOT, "screenshots")
REPORT_DIR       = os.path.join(ROOT, "reportPDF")
LOGO_PATH        = os.path.join(DATA_DIR, "photo", "Swing-icon.png")
BULK_INJECT_DATA = os.path.join(DATA_DIR, "User_Bulk_Inject.xlsx")
