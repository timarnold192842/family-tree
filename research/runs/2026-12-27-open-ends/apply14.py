"Six more stories, four Swedish grades, and corrections. Run once, December 27, 2026."
import sys,json,re,html;sys.path.insert(0,'scripts')
from records import *
T=json.load(open('research/runs/2026-12-27-open-ends/stories-3/stories.json'));P='src/old/page.html';s=open(P,encoding='utf-8').read();raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw)
k=free_keys(1)[0];I='research/runs/2026-12-26-keystones/michigan/1900-merritt-zoellman-michael-susanna-as-selwin-crop.jpg'
record(k,'1900-census-zoellman-as-selwin-merritt','1900','The Zoellmans, written down as Selwin','Census',
"In 1900 a census taker in Merritt Township wrote \"Selwin\" for a farmer called Michel and his wife, Jozanna. They were very likely Michael and Susanna Zoellman. He was born in April 1826 and came in 1873, and both fit. Jozanna said she had borne six children, and three were living. Next door was Henry Zallman, born in August 1856.",
[42,43],'Merritt Township, Bay County, Michigan','1900 U.S. census, Merritt Township, Bay County, Michigan, families 281 and 282, lines 72 to 75. Internet Archive','https://archive.org/details/12thcensusofpopu701unit/page/n875/mode/1up',[(I,0,0,1,1)],
[('Michel and Jozanna','Married 49 years. Both came in 1873.',0,.155,0,.95,.36),('Henry Zallman','Next door.',0,.155,.36,.95,.6)],
unsure="Selwin isn't Zoellman, so this rests on the first names, his birth month and year, the year they came and the place. The Arndts were five houses on.",
original='72 Selwin Michel, head, Apr 1826, 74, married 49 years, Germany, 1873, farmer\n73 Jozanna, wife, Oct 1829, 70, 6 children, 3 living, 1873\n74 Zallman Henry, head, Aug 1856, 43, Germany, 1873, farmer\n75 Henrietta, wife, Apr 1862, 38, 1881',width=2400,licence='U.S. census. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, scanned by the Internet Archive')
for i in('42','43'):
    if i in F['E']:F['E'][i][1]+=k
def sw(n,x,y):
    assert x in T[n]['text'],(n,x);T[n]['text']=T[n]['text'].replace(x,y)
sw(2,"The census says her mother, Susanna, came in 1873 too.","The census says Susanna, who was probably her mother, came in 1873 too.")
DOCS={2:['1873-03-03-bark-marco-polo-michael-zoellmann','1900-census-zoellman-as-selwin-merritt','1910-census-arndt-merritt','1920-census-arndt-merritt'],4:['1880-census-index-vaglosa-rudskoga-andersson','1900-census-index-guttebol-rudskoga-olsson','1900-census-index-sodra-rada-svensson','1930-census-index-haga-amneharad-olsson']}
Y=['1981','1860','1873','1890','1880','1751'];ids=re.findall(r'id="story-([^"]+)"',s)
for n in sorted(range(6),key=lambda n:Y[n]):
    t=T[n];y=q=Y[n]
    while q in ids:q=y+chr(ord((q[4:] or '`')[-1])+1)
    ids.append(q);body=''.join(f'<p>{html.escape(p.strip(),quote=False)}</p>' for p in (t['text']+'\n\n'+t['history']).split('\n\n') if p.strip())
    art=f'<article id="story-{q}"><b>{y}</b><div><h3>{html.escape(t["title"],quote=False)}</h3>{body}<small>{html.escape(t["small"],quote=False)}</small></div></article>\n'
    pos=min(m.start() for m in re.finditer(r'<article id="story-(\d{4})',s) if int(m[1])>int(y));s=s[:pos]+art+s[pos:]
    app['story'][q]={'docs':DOCS.get(n,t['records'][:4])}
    for p in t['people']:
        if p in F['GR']:F['ST'].setdefault(p,[]).append(int(q) if q.isdigit() else q)
        else:print('no GR',p)
    print(q,t['title'])
def rep(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x);s=s.replace(x,y)
rep("His son August emigrated to Michigan, where he died at 89, and August's daughter Matilda married Herman Draves.","His son August emigrated to Michigan, where he died at 89. The family's online tree makes our Matilda Draves his daughter, and for a while so did we. She probably wasn't (see 1890), so farm number 24 may belong to another family's story.")
rep("He'd had a sister named Lioba, who would have been ten.","He had a sister named Lioba, who was ten. A note beside her baptism says she lived until 1906.")
open(P,'w',encoding='utf-8').write(s)
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
for i,o in(('k40','father'),('k41','mother')):F['GR'][i]=[3,"The index to the 1900 census lists Karl Ragnar as a son in the house of Olof August Svensson and Maria Lovisa Vennerström in Södra Råda. It's a typed index. We haven't seen the page.","Karl Ragnar's birth entry, 1889, Södra Råda."]
for i in('k86','k87'):F['GR'][i]=[3,"The index to the 1880 census lists Kristina Albertina, born 1870, as a daughter in the house of Johan Gustaf Andersson and Sofia Lovisa Jansdotter. A soldier in the same parish had a daughter of the same name and year. Ours was called Johansson, so her father was a Johan, and the soldier was an Anders. It's a typed index.","Kristina Albertina's birth entry, 1870, Rudskoga."]
for i in('k42','k43'):F['GR'][i]=[3,"The index to the 1900 census lists Elin Maria as a daughter in the house of Olof Hildebrand Olsson and Kristina Albertina Johansson at Östra Guttebol, and in 1910 she's the oldest child there. It's a typed index. We haven't seen the page.","Elin Maria's birth entry, 1892, Visnum."]
n=0
for r in R:
    if r['file']=='1880-census-pomerening-ecorse.jpg':r['text']=r['text'].replace("she said she came to America in the 1890s.","she told three censuses that she came to America in 1887, 1891 or 1893.");n+='1893' in r['text']
    if r['file']=='1950-03-31-census-dade-lee.jpg':r['text']+=" Mallie, 33, was keeping house. The form says she did no other work that week and had no job, though her obituary has her starting at a drive-in about 1947.";n+=1
assert n==2;save();edit('scripts/test.py',("g.locator('.st').count()==77","g.locator('.st').count()==83"))
