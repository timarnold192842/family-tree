# One-time: pull the tables out of the hand-built page into data/*.json
import json,shutil
from playwright.sync_api import sync_playwright as S
src='/home/claude/site/out/index.html';tmp='/home/claude/site/out/_x.html'
t=open(src).read();i=t.rindex('}</script>')
js="""window.__D=()=>({people:[...P,...KP].map(p=>({id:p[0],name:p[2],dates:p[3],bio:p[4],exact:FD[p[0]]||null,relation:rel(p[0]),evidence:ev(p[0])[0],source_keys:[...ev(p[0])[1]],ancestry_records:REC[p[0]]||[],stories:ST[p[0]]||[]})),sources:Q,work:WK,
stories:[...document.querySelectorAll('#stories article')].map(a=>({id:a.id,year:a.querySelector('b').textContent,title:a.querySelector('h3').textContent,text:[...a.querySelectorAll(':scope>div>p')].map(x=>x.innerText),source:a.querySelector('small')?.innerText})),
questions:[...document.querySelectorAll('#help ol>li')].map(l=>({q:l.querySelector('h3').textContent,detail:l.querySelector('p').textContent})),
documents:[...document.querySelectorAll('#pages img')].map(i=>({file:i.getAttribute('src'),alt:i.alt,transcription:TX[i.getAttribute('src').split('/').pop()]||null}))});"""
open(tmp,'w').write(t[:i]+js+t[i:])
with S() as p:
    g=p.chromium.launch().new_page();g.goto('file://'+tmp);g.wait_for_timeout(600);d=g.evaluate('__D()')
import os;os.remove(tmp)
for k,v in d.items(): json.dump(v,open(f'data/{k}.json','w'),ensure_ascii=False,indent=1);print(k,len(v))
