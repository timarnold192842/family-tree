"Six stories, and corrections found while writing them. Run once, December 27, 2026."
import sys,json,re,html;sys.path.insert(0,'scripts')
from records import *
T={t['number']:t for t in json.load(open('research/runs/2026-12-27-open-ends/stories/stories.json'))};P='src/old/page.html';s=open(P,encoding='utf-8').read();raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw)
def sw(n,a,b):
    assert a in T[n]['text'],(n,a);T[n]['text']=T[n]['text'].replace(a,b)
sw(16,'When Rebecca Hase lay dying in Pausa, she begged her husband not to forsake their two youngest children. The older ones had already had more from her than those two ever would.','In her last illness, Rebecca Hase of Pausa begged her husband not to forsake their two youngest children. They had had less from their mother than the others.')
sw(24,'and his son would nurse him as a child should','and his son would nurse him')
sw(21,'Maybe the clerk ticked the wrong box.',"Maybe the clerk ticked the wrong box. On the same page he marked another woman married, with only daughters in the house.")
Y={16:('1678','1678'),17:('1698','1698'),19:('1900','1900'),21:('1870','1870'),24:('1715','1715'),25:('1687','1687')}
ids=re.findall(r'id="story-([^"]+)"',s);files={r['file'].rsplit('.',1)[0] for r in R};new=[]
for n,(y,_) in sorted(Y.items(),key=lambda v:v[1]):
    t=T[n];k=y
    while k in ids:k=y+chr(ord((k[4:] or '`')[-1])+1)
    ids.append(k)
    body=''.join(f'<p>{html.escape(p.strip(),quote=False)}</p>' for p in (t['text']+'\n\n'+t['history']).split('\n\n') if p.strip())
    art=f'<article id="story-{k}"><b>{y}</b><div><h3>{html.escape(t["title"],quote=False)}</h3>{body}<small>{html.escape(t["small"],quote=False)}</small></div></article>\n'
    pos=min(m.start() for m in re.finditer(r'<article id="story-(\d{4})',s) if int(m[1])>int(y));s=s[:pos]+art+s[pos:]
    bad=[d for d in t['records'] if d not in files];assert not bad,bad
    app['story'][k]={'docs':t['records'][:4]}
    for p in t['people']:
        if str(p) in F['GR']:F['ST'].setdefault(str(p),[]).append(int(k) if k.isdigit() else k)
        else:print('no GR',p)
    new.append(k);print(k,t['title'],t['records'][:4])
open(P,'w',encoding='utf-8').write(s)
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
def note(t,i,a,b):
    for r in F[t]:
        if str(r[0])==i:assert a in r[4],(i,a);r[4]=r[4].replace(a,b);return
    raise SystemExit(i)
note('KP','k101','In 1880 she was still farming beside her sons.','In 1880 she was keeping house for her son James, with John next door. The clerk marked her married, not widowed, but listed no husband.')
note('P','6157','On her sickbed she begged him to look after their two youngest.','She was his first wife. On her sickbed she begged him to look after their two youngest.')
F['GR']['6157'][1]="In 1685 her children Heinrich and Anna Maria call Hans Georg their brother. In 1678 the clerk calls their mother Wolfgang's first wife, and Wolfgang wrote that the older children had more from their mother than the two youngest. So Hans Georg was very likely hers too, but no page says it in one sentence."
n=0
for c in S:
    if c['name'].startswith('Index to the estate books, Bartow'):c['note']="A William Crow died in Bartow County about 1867, leaving young children and a widow, Susan E. Crow. We have since read the estate returns. His children each took sixty dollars, and Margaret Crow Countryman isn't among them, so he wasn't her father.";n+=1
    if c['name'].startswith("Pausa town book no. 006: Wolfgang Hase's will"):c['facts'].insert(1,'The clerk wrote that this was his first wife, who had loved and honored him and looked after his household well. His second wife was there and put her seal to the will.');n+=1
assert n==2;n=0
for r in R:
    if r['file']=='1910-04-27-census-wolf-pen-john-lee.jpg':r['text']+=" Fannie had borne three children and one was living, but no child is listed in the house.";n+=1
    if r['file']=='1922-07-29-death-john-lee.jpg':r['text']+=" John is marked as a widower.";n+=1
    if r['file']=='1880-06-23-census-bartow-countryman.jpg':r['text']+=" On the same page another woman with only daughters at home is marked married too.";n+=1
    if r['file']=='1900-census-powell-dade-county.jpg':r['text']+=" Hattie is down as born in February 1885 and Effie in July 1885, so one date is wrong, or they had different mothers.";n+=1
assert n==4;save()
edit('src/book.md',("In 1830 Andrew was up in the hills of Habersham County. His next-door neighbor was Anderson Massey, and a William Crow was four names away. By 1840 Andrew had moved to Cass County, and Anderson Massey was next door again.[^cass40] That December a Peter Crow married a Nancy Countryman there.[^hab]","In 1830 Andrew was up in the hills of Habersham County. His next-door neighbor was Anderson Massey, and a William Crow was four names away. That December a Peter Crow married a Nancy Countryman there.[^hab] By 1840 Andrew had moved to Cass County, and Anderson Massey was next door again.[^cass40]"))
t=open('scripts/test.py').read();a="g.locator('.st').count()==65";assert t.count(a)==1;open('scripts/test.py','w').write(t.replace(a,"g.locator('.st').count()==71"))
print(new)
