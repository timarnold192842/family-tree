#!/bin/sh
# Copy site/ to web/public/ and send it to Cloudflare. "sh web/publish.sh copy" only makes the copy.
# Tim's standing yes, December 29, 2026: run it after every finished batch. What may go up: see docs/PUBLISHING.md
set -e
cd "$(dirname "$0")/.."
[ -s site/index.html ] || { echo "No site/. Run sh scripts/build.sh first."; exit 1; }
mkdir -p web/public
rsync -a --delete --exclude .DS_Store --exclude README.txt --exclude ancestry-records.csv --exclude evidence-log.csv site/ web/public/
# The two spreadsheets stay here, so take out the sentence that offers them
python3 - <<'PY'
import re
p='web/public/app.js'; t=open(p,encoding='utf-8').read()
t,n=re.subn(r' Two spreadsheets come with the site: .*?</a>\.(?=</p>)','',t)
assert n==1 and '.csv' not in t, 'The spreadsheet sentence in app.js has changed. Fix web/publish.sh'
open(p,'w',encoding='utf-8').write(t)
PY
echo "$(find web/public -type f | wc -l) files, $(du -sh web/public | cut -f1)"
[ -z "$(find web/public -type f -size +25M)" ] || { echo "A file is over Cloudflare's 25 MB limit."; exit 1; }
[ "$1" = copy ] && exit 0
cd web && npx wrangler deploy
