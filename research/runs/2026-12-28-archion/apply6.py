"Fixes from claims-3. Run once."
import sys,json;sys.path.insert(0,'scripts')
from records import edit
for c in json.load(open('research/runs/2026-12-28-archion/claims-3/claims.json')):edit(c['file'],(c['now'],c['replace_with']))
