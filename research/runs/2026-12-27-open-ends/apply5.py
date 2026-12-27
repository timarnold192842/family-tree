"John Lee's conflicting records, and the story of Homer's brother. Run once, December 27, 2026."
import sys,json,re,html;sys.path.insert(0,'scripts')
from records import *
t={t['number']:t for t in json.load(open('research/runs/2026-12-27-open-ends/stories/stories.json'))}[20]
P='src/old/page.html';s=open(P,encoding='utf-8').read();raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw)
ids=re.findall(r'id="story-([^"]+)"',s);y=k='1985'
while k in ids:k=y+chr(ord((k[4:] or '`')[-1])+1)
body=''.join(f'<p>{html.escape(p.strip(),quote=False)}</p>' for p in (t['text']+'\n\n'+t['history']).split('\n\n') if p.strip())
art=f'<article id="story-{k}"><b>{y}</b><div><h3>{html.escape(t["title"],quote=False)}</h3>{body}<small>{html.escape(t["small"],quote=False)}</small></div></article>\n'
later=[m.start() for m in re.finditer(r'<article id="story-(\d{4})',s) if int(m[1])>int(y)]
pos=min(later) if later else [m.end() for m in re.finditer('</article>\n',s)][-1]
s=s[:pos]+art+s[pos:];files={r['file'].rsplit('.',1)[0] for r in R}
assert all(d in files for d in t['records']);app['story'][k]={'docs':t['records'][:4]}
for p in t['people']:F['ST'].setdefault(p,[]).append(int(k) if k.isdigit() else k)
open(P,'w',encoding='utf-8').write(s)
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
for r in F['KP']:
    if r[0]=='k48':
        a="The day and county of his birth come from a gravestone listing.";assert a in r[4]
        r[4]=r[4].replace(a,a+" The records disagree about him. The 1900 census agrees with 1861 and South Carolina, but puts both his parents down as born in Georgia. In 1910 he's 55, and born in Georgia, and his death certificate makes him about 65, born in Georgia. His parents haven't been found.")
save();edit('scripts/test.py',("g.locator('.st').count()==73","g.locator('.st').count()==74"));print(k)
