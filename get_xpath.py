"""
Usage:
    python get_xpath.py login
    python get_xpath.py homepage
    python get_xpath.py swing_pass

Opens the target page in a headed browser with the Playwright Inspector.
Click on any element to see its CSS selector and XPath, then copy them
into the matching locators/ file.
"""

import sys
import re
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import sync_playwright

from SWING_ADMIN_PANEL.config import BASE_URL, ADMIN_EMAIL, ADMIN_PASSWORD

SCRIPTS_DIR = os.path.join(os.path.dirname(__file__), "test_scripts")


def read_script(name: str) -> dict:
    path = os.path.join(SCRIPTS_DIR, f"{name}.md")
    if not os.path.exists(path):
        print(f"[ERROR] No test script found: {path}")
        sys.exit(1)

    content = open(path).read()

    tc_id      = re.search(r"tc_id:\s*(.+)",       content)
    tc_name    = re.search(r"tc_name:\s*(.+)",     content)
    loc_file   = re.search(r"locator_file:\s*(.+)", content)
    steps      = re.findall(r"^\d+\.\s+(.+)$", content, re.MULTILINE)

    return {
        "tc_id":        tc_id.group(1).strip()    if tc_id    else name,
        "tc_name":      tc_name.group(1).strip()  if tc_name  else "",
        "locator_file": loc_file.group(1).strip() if loc_file else "",
        "steps":        steps,
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python get_xpath.py <script_name>")
        print("  e.g: python get_xpath.py login")
        sys.exit(1)

    script_name = sys.argv[1].lower().replace(".md", "")
    info        = read_script(script_name)

    print("\n" + "=" * 60)
    print(f"  Script : {script_name}.md")
    print(f"  TC     : {info['tc_id']} — {info['tc_name']}")
    print(f"  Feeds  : locators/{info['locator_file']}")
    print("=" * 60)
    print("\nSteps to find XPaths for:")
    for i, step in enumerate(info["steps"], start=1):
        print(f"  {i}. {step}")
    print("\nThe browser will open and PAUSE — the Playwright Inspector will appear.")
    print("Click any element in the browser to see its selector.")
    print("Copy selectors into: locators/" + info["locator_file"])
    print("Press RESUME in the Inspector when done.\n")

    needs_login = script_name in ("homepage", "swing_pass")

    os.environ["PWDEBUG"] = "1"

    with sync_playwright() as p:
        browser = p.webkit.launch(headless=False)
        context = browser.new_context()
        page    = context.new_page()

        page.goto(BASE_URL)

        if needs_login:
            print("[INFO] Logging in automatically so you land on the right page...")
            page.locator("input[type='email']").fill(ADMIN_EMAIL)
            page.locator("input[type='password']").fill(ADMIN_PASSWORD)
            page.locator("button[type='submit']").click()
            page.wait_for_load_state("networkidle")
            print("[INFO] Logged in. Inspector is now open — explore and find your selectors.\n")

        page.pause()

        browser.close()

    print("\n[DONE] Update locators/" + info["locator_file"] + " with the selectors you found.")


if __name__ == "__main__":
    main()
