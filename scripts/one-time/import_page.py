# One-time: lift the tables out of the old single page into data/family.json
import json
from playwright.sync_api import sync_playwright as S
K='P KP Q REC E FD ST DC MP WK TX'.split()
t=open('/home/claude/site/out/index.html').read();i=t.rindex('}</script>');tmp='/home/claude/site/out/_x.html'
open(tmp,'w').write(t[:i]+'window.__D=()=>({'+','.join(K)+'});'+t[i:])
with S() as p:
    g=p.chromium.launch().new_page();g.goto('file://'+tmp);g.wait_for_timeout(600);d=g.evaluate('__D()')
import os;os.remove(tmp);json.dump(d,open('data/family.json','w'),ensure_ascii=False,indent=1);print({k:len(v) for k,v in d.items()})
