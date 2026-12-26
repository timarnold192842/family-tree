# Screenshots of the app at two sizes: python3 scripts/shots.py outdir [name ...]
import sys,time
from playwright.sync_api import sync_playwright as S
out=sys.argv[1];only=set(sys.argv[2:]);import os;U='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'../site/index.html'))
def run(g,w,errs):
    def shot(n):
        if not only or n in only:g.screenshot(path=f'{out}/{n}-{w}.png')
    def go(h,ms=900):g.goto('about:blank');g.goto(U+h);g.wait_for_timeout(ms)
    want=lambda *n:not only or only&set(n)
    if want('tree','treeall','zoom'):
        go('',2600);shot('tree');g.evaluate("Tree.whole()");g.wait_for_timeout(1000);shot('treeall');g.evaluate("Tree.zoom(3)");g.wait_for_timeout(700);shot('zoom')
    if want('person'):go('#tree/p/32',2200);shot('person')
    if want('person2'):go('#tree/p/6144',2200);shot('person2')
    if want('sure'):go('',2000);g.click('#cm');g.wait_for_timeout(500);shot('sure')
    if want('list'):go('',900);g.click('#seg [data-s="1"]');g.wait_for_timeout(500);shot('list')
    if want('lives'):go('',900);g.click('#seg [data-s="2"]');g.wait_for_timeout(2000);shot('lives')
    if want('records'):go('#documents',1400);shot('records')
    if want('view'):go('#documents/d/1853-06-13-bark-celle-arnold-gerhaeuser-closeup',1200);shot('view')
    if want('mark'):go('#documents/d/1848-09-24-marriage-entry-140-closeup',900);g.click('.rg button:nth-child(4)');g.wait_for_timeout(1100);shot('mark')
    if want('stories'):go('#timeline',900);g.evaluate("document.querySelector('#s-1853').scrollIntoView()");g.wait_for_timeout(700);shot('stories')
    if want('places'):go('#places',2500);shot('places')
    if want('mill'):go('#places',1600);g.evaluate("Places.tour(1)");g.wait_for_timeout(2600);shot('mill')
    if want('follow'):go('#places',1600);g.evaluate("Places.follow('12')");g.wait_for_timeout(2800);shot('follow')
    if want('farm'):go('#places',1500);g.evaluate("Places.farm()");g.wait_for_timeout(1500);shot('farm')
    if want('book'):go('#book',900);shot('book')
    if want('book2'):go('#book',900);g.evaluate("document.querySelectorAll('.ch figure')[1]?.scrollIntoView({block:'center'})");g.wait_for_timeout(700);shot('book2')
    if want('notes'):go('#notes',700);shot('notes')
    if want('search'):go('',900);g.click('#find');g.fill('#q','kolb');g.wait_for_timeout(400);shot('search')
with S() as p:
    b=p.chromium.launch()
    for w,h,t in((1440,860,False),(390,800,True)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=t,is_mobile=t,device_scale_factor=2 if t else 1);g=c.new_page();e=[]
        g.on('pageerror',lambda x:e.append(str(x)));g.on('requestfailed',lambda r:e.append('failed '+r.url[-70:]) if 'geodatenzentrum' not in r.url and 'ERR_ABORTED' not in str(r.failure) else 0)
        run(g,w,e);print(w,'errors',e[:6],'wide',g.evaluate('document.documentElement.scrollWidth'));c.close()
