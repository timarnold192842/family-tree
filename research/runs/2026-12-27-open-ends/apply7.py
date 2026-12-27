"The McKaigs were Severe Powell's neighbors, and a clipping of 1883. Run once, December 27, 2026."
import sys,json,re;sys.path.insert(0,'scripts')
from records import *
K='research/runs/2026-12-27-open-ends/klan/';a,b=free_keys(2)
A=K+'1870-dade-ga-census-powell-saviare.jpg';M=K+'1870-dade-ga-census-francis-and-john-mckaig.jpg'
record(a,'1870-08-06-census-dade-powell-mckaig','1870-08-06','Severe Powell and his neighbors, the McKaigs','Census',
"In August 1870, about a month before the Klan came, \"Powel Saviare,\" a farmer of 30, was living in Dade County with Florida, 18, and Nancy, 3. That's very likely our Pete. Seven and eight houses on are Francis McKaig, 25, and John McKaig, 34. The next year an F. McKaig was named as one of the men who whipped Severe Powell, and a J. P. McKaig said he had given the order.",
['k52'],'Dade County, Georgia','1870 U.S. census, Dade County, Georgia, post office Trenton, pages 74 and 75, dwellings 579, 586 and 587. National Archives microfilm M593, reel 146. Internet Archive','https://archive.org/details/populationschedu0146unit/page/n231',
[(A,.10,.06,.91,.145),(A,.10,.63,.91,.708),(M,.115,.605,.885,.665)],
[('Powel Saviare, 30','With Florida, 18, and Nancy, 3. He owned land worth $200.',1,.105,.638,.90,.70),('Francis McKaig, 25','In the house of Elizabeth McKaig, 69, a widow.',2,.12,.61,.88,.647),('John McKaig, 34','A farmer, next door to Francis.',2,.12,.645,.88,.664),('Place and date','Dade County, August 6 and 9, 1870.',0,.105,.08,.90,.143)],
unsure="The census doesn't give middle names or say who was in the Klan. That these two are the F. and J. P. McKaig of the case is very likely, from the names and the place.",
original='25 Powel Saviare, 30, M, W, farmer, $200, $400, Georgia\n26 Florida, 18, F, W, keeping house\n27 Nancy, 3, F, W\n\n24 McKaig Elizabeth, 69, F, W, widow, keeping house, North Carolina\n25 Francis, 25, M, W, farmer, Georgia\n26 McKaig John, 34, M, W, farmer, $400, $175, Tennessee',
licence='U.S. census. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, scanned by the Internet Archive')
record(b,'1883-10-24-newspaper-sevier-powell-daughter','1883-10-24','Conjured with a graveyard rabbit\'s foot','Newspaper',
"The Chattanooga Times told how James Gann's wife, five months married, ran off with Henry Copenger. It calls her \"a daughter of Sevier Powell, one of the best known citizens in that section,\" the southwest corner of Walker County, Georgia. She said Copenger had conjured her with the \"left hind foot of a graveyard rabbit.\" The paper mocks her schooling and her neighbors.",
['k52'],'Walker County, Georgia','Juniata Sentinel and Republican, Mifflintown, Pennsylvania, October 24, 1883, page 2, copied from the Chattanooga Times','https://archive.org/details/per_juniata-sentinel-and-republican_juniata-sentinel-and-republican_1883-10-24_1/page/n1',
[(K+'1883-10-24-sevier-powell-daughter-gann-crop.jpg',0,0,1,1)],[('A daughter of Sevier Powell','She had been married about five months.',0,.1,.2,.95,.355),('The rabbit\'s foot','What she said when they were caught.',0,.1,.83,.95,.96)],
unsure="Her first name isn't given. She was probably Nancy, who would have been about 16. That this Sevier Powell is our Pete is probable: he was in Walker County in 1880 with a daughter Nancy, 13.",width=1100,licence='Newspaper of 1883, public domain in the United States.',publisher='Internet Archive')
for r in F['KP']:
    if r[0]=='k52':
        x="He testified against them in 1871. He was probably Pete.";assert x in r[4]
        r[4]=r[4].replace(x,"In December 1871 he told his story to a federal commissioner in Atlanta, though he said he couldn't name the men. He was very likely Pete. The month before the whipping, two McKaigs lived seven and eight houses from him, and men of that name were in the case. In 1883 a Chattanooga paper called a Sevier Powell of Walker County \"one of the best known citizens in that section.\"")
F['E']['k52'][1]+=a+b
P='src/old/page.html';s=open(P,encoding='utf-8').read();raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw)
def sw(x,y):
    global s
    assert s.count(x)==1,x;s=s.replace(x,y)
sw("One of the McKaigs who whipped him, he said, had been at her house with him a few days before.</p>","One of the McKaigs who whipped him, he said, had been at her house with him a few days before.</p><p>They were neighbors. The census of August 1870, taken about a month before, has Powell at house 579, and Francis and John McKaig at 586 and 587.</p>")
sw("were held for trial on bonds of $2,500 each. We don't know how it ended.","were held for trial on bonds of $2,500 each. We don't know how it ended. The last trace is in September 1872, when \"the Ku-Klux cases\" were put down for a hearing in Atlanta, and the paper doesn't say which ones.")
sw("Severe Powell was probably Pete S. Powell, Kelly's ancestor. The name, the county and the years fit, but the paper doesn't give his age or name a wife.","Severe Powell was very likely Pete S. Powell, Kelly's ancestor. The name, the county, the years and the neighbors fit, but the paper doesn't give his age or name a wife.")
app['story']['1870']['docs']=['1870-08-06-census-dade-powell-mckaig']+app['story']['1870']['docs']
ids=re.findall(r'id="story-([^"]+)"',s);k='1883'
while k in ids:k='1883'+chr(ord((k[4:] or '`')[-1])+1)
art=f'<article id="story-{k}"><b>1883</b><div><h3>The left hind foot of a graveyard rabbit</h3>'+''.join(f'<p>{p}</p>' for p in(
"In September 1883 a young wife from Walker County, Georgia, ran away to Chattanooga with a man named Henry Copenger. Another couple ran away with them. The husband, James Gann, came after her with a posse, and Copenger was arrested. The other two agreed to marry and were married on the spot. Mrs. Gann wouldn't go home. She tried to get into the jail with Copenger.",
"The story went around the country. The New York Times had it, and so did a small paper in Pennsylvania, copied from the Chattanooga Times. That one adds two things. She was \"a daughter of Sevier Powell, one of the best known citizens in that section.\" And she said it wasn't her doing: Copenger had conjured her \"with the left hind foot of a graveyard rabbit.\"",
"The papers were laughing at her. They called her comely, badly schooled and full of the superstitions of her region. A rabbit's foot from a graveyard was a well-known charm in the South, though, and she may have meant it.",
"None of the reports gives her first name. Sevier was very likely Pete S. Powell, Kelly's ancestor. In 1880 he was living in Walker County with a daughter, Nancy, who was 13. If she was the bride, she was about 16. We don't know what became of her."))+"<small>The New York Times, September 19, 1883, page 2; Juniata Sentinel and Republican, October 24, 1883, page 2, from the Chattanooga Times; 1880 census, Walker County, Georgia</small></div></article>\n"
pos=min(m.start() for m in re.finditer(r'<article id="story-(\d{4})',s) if int(m[1])>1883);s=s[:pos]+art+s[pos:];open(P,'w',encoding='utf-8').write(s)
app['story'][k]={'docs':['1883-10-24-newspaper-sevier-powell-daughter','1880-06-census-powell-walker-county']};F['ST'].setdefault('k52',[]).append(k)
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
save();edit('scripts/test.py',("g.locator('.st').count()==75","g.locator('.st').count()==76"));print(k)
