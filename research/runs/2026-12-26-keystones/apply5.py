"Fourteen stories, and corrections found while writing them. Run once, December 27, 2026."
import sys,json,re,html;sys.path.insert(0,'scripts')
from records import *
T=json.load(open('research/runs/2026-12-26-keystones/stories/stories.json'));P='src/old/page.html';s=open(P,encoding='utf-8').read();app=json.load(open('data/app.json'));raw=open('data/app.json',encoding='utf-8').read()
ids=re.findall(r'id="story-([^"]+)"',s);files={r['file'].rsplit('.',1)[0] for r in R}
Y={1:'1936',2:'1880',3:'1883',4:'1831',5:'1612',6:'1698',7:'1783',8:'1840',9:'1868',10:'1850',12:'1910',13:'1929',14:'1819',15:'1988'}
SRC={1:"Death certificates of 1923, 1936 and 1967, a draft card, a gravestone listing for Celia, and Homer's obituary",2:'The 1857 inventory of Henry Yarborough\'s estate and the 1880 census of Bartow County. We haven\'t looked for Oliver in 1870 yet',3:'Deaths in Fulda cathedral parish, 1883 and 1884, and the marriage of 1892',4:'Family book of Fulda cathedral parish, begun in 1854 from older books',5:'Pausa town books nos. 002 to 005, and the Mühltroff court book of 1643 (in German), Saxon State Archive',6:'Pausa town book no. 009 (in German), Saxon State Archive',7:'Pausa court book no. 046 (in German), Saxon State Archive',8:'Manfred Kessler\'s house history of Neuendettelsau, 1998 (in German), and the church book of 1827',9:'Baptism, marriage and family books of Fulda cathedral parish',10:'Censuses of 1830 to 1860. For 1830 we have only an index',12:"Emma's death certificate, the 1910 and 1920 censuses, and two obituaries",13:"William and Martha's death certificates, and the censuses of 1880 to 1920",14:'A typed copy of the will of Robert Grigg, 1819',15:"Callie's obituary, and the censuses of 1900 to 1950"}
new=0
for i,t in enumerate(T,1):
    if i not in Y:continue
    y=Y[i];k=y
    while k in ids:k=y+chr(ord((k[4:] or '`')[-1])+1)
    ids.append(k);x=t['text']
    if i==10:
        a=" and he would have grown up knowing how to talk with her";assert a in x;x=x.replace(','+a,'')
    body=''.join(f'<p>{html.escape(p.strip(),quote=False)}</p>' for p in x.split('\n\n') if p.strip())
    art=f'<article id="story-{k}"><b>{y}</b><div><h3>{html.escape(t["title"],quote=False)}</h3>{body}<small>{html.escape(SRC[i],quote=False)}</small></div></article>\n'
    later=[m for m in re.finditer(r'<article id="story-(\d{4})',s) if int(m[1])>int(y)]
    pos=min((m.start() for m in later),default=None);assert pos is not None or i==15
    if pos is None:pos=[m for m in re.finditer('</article>\n',s)][-1].end()
    s=s[:pos]+art+s[pos:]
    docs=[re.sub(r'^capture/records/','',q.split(' ')[0]).rsplit('.',1)[0] for q in t['sources'] if q.startswith('capture/records/')]
    app['story'][k]={'docs':[d for d in docs if d in files][:4]}
    for p in t['people']:
        p=str(p)
        if p in F['GR'] or p in('5','7'):F['ST'].setdefault(p,[]);F['ST'][p].append(int(k) if k.isdigit() else k)
    new+=1;print(k,t['title'],app['story'][k]['docs'])
open(P,'w',encoding='utf-8').write(s)
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
# corrections
for r in R:
    if r['file']=='1914-03-27-death-caroline-rezek-draves.jpg':r['text']=r['text'].replace("so she may have married again, to a man named Kraft. Or the clerk may have misheard Draves. We don't know yet.","and the 1900 and 1910 censuses show that she had married again, to Edward Kraft.");assert 'Edward Kraft' in r['text']
    if r['file']=='1900-06-07-census-dade-slaton.jpg':r['text']=r['text'].replace("This proves who Callie Powell's parents were. In 1900","This is our best record of who Callie Powell's parents were. In 1900");assert 'best record' in r['text']
for c in S:
    if c['name']=='Michigan death certificate: Caroline Draves, 1914':c['facts'][0]='The clerk wrote her name as Caroline Kraft. She had married again, to Edward Kraft, by 1900.'
for i,n in(('20',12),('21',12),('384',5),('768',5),('6144',7),('6145',7),('37',8),('44',7),('45',7)):F['TR'].setdefault(i,{})['n']=n
c=0
for m in F['MV'] if isinstance(F['MV'],list) else F['MV'].values():
    if isinstance(m,list):
        for j,v in enumerate(m):
            if v=='Cornwall to Ontario, about 1850':m[j]='Cornwall to Ontario, 1840s';c+=1
print('moves',c);save()
edit('src/book.md',("Around 1850 they left for Ontario.","Some time in the later 1840s they left for Ontario."),("He had six more years of fishing. He died in December 1737,","Caspar had six more years of fishing. He died in December 1737,"))
print(new,'stories')
