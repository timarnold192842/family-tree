# Draw an archive card for every source we can't keep a picture of (modern pages under copyright), and for each history source.
# The card holds the name, publisher, date, what it tells us in our own words, and the address written out, so nothing depends on a link.
import json,os,re,glob,hashlib,html
from playwright.sync_api import sync_playwright
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
L=lambda p:json.load(open(p)) if os.path.exists(p) else []
O='capture/sources/cards/';os.makedirs(O,exist_ok=True);jobs={}
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower().encode('ascii','ignore').decode()).strip('-')[:60]
S=L('capture/sources/sources.json')
for e in S:
    if e.get('card') or not(e.get('doc') or e.get('file')):jobs['source-'+slug(e['name'])]=(e.get('kind') or 'source',e['name'],e.get('publisher',''),e.get('date',''),e.get('facts',[]),e.get('url',''),e.get('viewed','December 22, 2026'))
H={}
for f in sorted(glob.glob('research/context-*.json')):
    for i in json.load(open(f))['items']:
        for s in i['sources']:
            h=H.setdefault(s['name'],[s,[]]);x=s.get('says','')
            if x and x not in h[1]:h[1].append(x)
for n,(s,f) in H.items():jobs['history-'+slug(n)]=('history',n,s.get('publisher',''),s.get('date',''),f,s.get('url',''),'December 22, 2026')
css=open('src/fonts.css').read();e=html.escape;known=L(O+'made.json') or {}
def sig_(v):return hashlib.md5(json.dumps(list(v)).encode()).hexdigest()
if all(known.get(k)==sig_(v) and os.path.exists(O+k+'.jpg') for k,v in jobs.items()):
    print('cards:',len(jobs),'drawn now: 0');raise SystemExit  # nothing to draw, so no browser needed
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':900,'height':600},device_scale_factor=1.4);n=0
    g.set_content(f'<style>{css} *{{box-sizing:border-box}}body{{margin:0;background:#f4efe2;color:#24211a}}#c{{padding:54px 62px 46px;border-top:14px solid #b23a24;min-height:560px;display:flex;flex-direction:column}}small{{font:500 17px Figtree;letter-spacing:.02em;color:#7a5c3a}}h1{{font:400 44px/1.12 "Libre Caslon Display";margin:10px 0 8px}}.p{{font:400 20px Figtree;color:#5d574a;margin:0 0 26px}}h2{{font:400 25px "Libre Caslon Display";margin:0 0 10px}}ul{{margin:0 0 30px;padding-left:22px}}li{{font:400 20px/1.45 "Libre Caslon Text";margin-bottom:7px}}.f{{margin-top:auto;border-top:1px solid #cfc5ae;padding-top:16px;font:400 15px/1.5 Figtree;color:#6b6455;overflow-wrap:anywhere}}</style><div id=c></div>')
    for k,(kind,name,pub,date,facts,url,seen) in jobs.items():
        sig=hashlib.md5(json.dumps([kind,name,pub,date,facts,url,seen]).encode()).hexdigest()
        if known.get(k)==sig and os.path.exists(O+k+'.jpg'):continue
        g.evaluate('h=>document.getElementById("c").innerHTML=h',f'<small>From our source archive</small><h1>{e(name)}</h1><p class=p>{e(", ".join(x for x in(pub,str(date)) if x and x not in name))}</p>'+(f'<h2>What it tells us</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in facts)}</ul>' if facts else '')+f'<div class=f>Our own notes, not a copy of the page. Viewed {e(seen)}.{"<br>Address then: "+e(url) if url else ""}</div>')
        if not n:g.wait_for_timeout(400)
        g.locator('#c').screenshot(path=O+k+'.jpg',type='jpeg',quality=84);known[k]=sig;n+=1
json.dump(known,open(O+'made.json','w'),indent=1);print('cards:',len(jobs),'drawn now:',n)
