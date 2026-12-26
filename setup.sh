#!/bin/sh
# One time only: sh setup.sh
cd "$(dirname "$0")" || exit 1
command -v python3 >/dev/null || { echo "Python 3 is missing. Install it from python.org, then run this again."; exit 1; }
python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt && .venv/bin/python -m playwright install chromium || exit 1
sh scripts/build.sh && echo "Done. Open site/index.html in a browser."
