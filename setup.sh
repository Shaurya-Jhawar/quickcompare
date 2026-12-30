#!/bin/bash
# One-time setup: private Python environment + Playwright's browser.
set -e
cd "$(dirname "$0")"
python3 -m venv .venv
source .venv/bin/activate
pip install -q --upgrade pip
pip install -q -r requirements.txt
playwright install chromium
echo "✅ Setup done. Test with:  source .venv/bin/activate && python try_search.py \"red bull\""
