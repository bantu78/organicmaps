#!/usr/bin/env bash
set -euo pipefail

python -m pip install -r requirements.txt
python -m playwright install --with-deps chromium

python - <<'PY'
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("data:text/html,<title>Playwright ready</title>")
    assert page.title() == "Playwright ready"
    browser.close()

print("Playwright Chromium is installed and working.")
PY
