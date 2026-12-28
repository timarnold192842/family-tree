"Michael's and Susanna's baptisms, the churches in today's obituaries. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
from records import _j
A,wa=_j('data/app.json');P_,wp=_j('data/parishes.json');T,wt=_j('data/story_trees.json')
K=free_keys(2);Z='research/runs/2026-12-28-archion/gollub-vandsburg-archion-2026-12-28/archion-gollub-'
ARC='Evangelisches Zentralarchiv in Berlin, through Archion. Downloaded by Tim for private use. Ask the archive before publishing it.'
U='https://www.archion.de/de/viewer/churchRegister/245619'
def add(n,*a,who,**k):
    record(K[n],*a,licence=ARC,publisher='Archion',**k)
    for i in who:
        e=F['E'][i]
        if K[n] not in e[1]:e[1]+=K[n]
        e[0]=3
PL='Klein Radowisk, West Prussia, now Małe Radowiska, Poland'
add(0,'1826-04-14-baptism-michael-zoellmann','1826-04-14','A son at half past seven in the evening','Baptism record',
 "Michael was born at Klein Radowisk on April 14, 1826, at half past seven in the evening. His father was the farmer Peter Zoellmann and his mother was Peter's wife, Anna Klietz. The book has him baptized the same day. His godparents were Johann Bonk, a farmer's son, and Maria Drews, both of the village.",['42','84','85'],PL,
 'Gollub country parish, baptisms 1825 to 1829, image 21, no. 25 of 1826. Evangelisches Zentralarchiv in Berlin, Archion',U,
 parts=[(Z+'1826-michael-zoellmann-taufe-bild21-crop.jpg',.518,.13,.985,.80)],
 original="[Left page] Klein Radowisk. 25. [Boys] 10.\n[Right page] Am 14 April 1826.\nDer Ackerwirth Peter Zoellmann zu Klein Radowisk und dessen Ehefrau Anna Klietz ließen ihr am 14 April 1826 i. e. am Vierzehnten April Ein Tausend achthundert und Sechs und Zwanzig um halb Acht Uhr des Abends daselbst gebornes Söhnchen, am Vierzehnten c. taufen und Michael nennen. Testes: Johann Bonk Ackerwirthssohn zu Klein Radowisk, Maria Drews geb. Rückin[?] Einwohnersfrau zu Klein Radowisk.",
 english="[Left page] Klein Radowisk. No. 25. Boys, no. 10.\n[Right page] On April 14, 1826.\nThe farmer Peter Zoellmann of Klein Radowisk and his wife, Anna Klietz, had their little son, born there on April 14, 1826, that is, the fourteenth of April, one thousand eight hundred and twenty-six, at half past seven in the evening, baptized on the fourteenth of this month and named Michael. Witnesses: Johann Bonk, a farmer's son of Klein Radowisk; Maria Drews, born Rück[?], a villager's wife, of Klein Radowisk.",
 unsure="A baptism on the same day as a birth at half past seven in the evening is odd. One of the dates may be a slip. Maria's maiden name is hard to read.",who=['42','84','85'])
add(1,'1828-10-19-baptism-susanna-maschke','1828-10-19','Susanna, one in the morning','Baptism record',
 "Susanna was born at Klein Radowisk on October 12, 1828, at one in the morning, and baptized a week later. Her father was the farmer Paul Maschke and her mother was his wife, Euphrosine Bonk. Her godparents were Paul Hapke, a tailor, and Maria Schmelzer, a farmer's wife who was born Bonk herself, so she was probably family.",['43','86','87'],PL,
 'Gollub country parish, baptisms 1825 to 1829, image 55, no. 47 of 1828. Evangelisches Zentralarchiv in Berlin, Archion',U,
 parts=[(Z+'1828-susanna-maschke-taufe-bild55-crop.jpg',.512,.08,.985,.97)],
 original="[Left page] Klein Radowisk. 47. [Girls] 25.\n[Right page] Am 19n October 1828.\nDer Ackerwirth Paul Maschke zu Klein Radowisk und dessen Ehefrau Euphrosine Bonk ließen ihr am 12n October 1828 i. e. am Zwölften October Ein Tausend achthundert und Acht und Zwanzig um Ein Uhr des Morgens daselbst gebornes Töchterchen, am Neunzehnten October c. taufen und Susanna nennen. Testes: Paul Hapke Schneider zu Klein Radowisk, Maria Schmelzer[?] geborne Bonk Ackerwirthsfrau zu Klein Radowisk.",
 english="[Left page] Klein Radowisk. No. 47. Girls, no. 25.\n[Right page] On October 19, 1828.\nThe farmer Paul Maschke of Klein Radowisk and his wife, Euphrosine Bonk, had their little daughter, born there on October 12, 1828, that is, the twelfth of October, one thousand eight hundred and twenty-eight, at one in the morning, baptized on the nineteenth of October of this year and named Susanna. Witnesses: Paul Hapke, tailor, of Klein Radowisk; Maria Schmelzer[?], born Bonk, a farmer's wife, of Klein Radowisk.",
 unsure="The family tree has October 9. The 1900 census has October 1829.",who=['43','86','87'])
row=lambda i:next(x for x in F['P'] if str(x[0])==i)
def note(i,*q):
    r=row(i)
    for a,b in q:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b)
G=F['GR'];M="Michael's baptism at Gollub, on April 14, 1826, names the farmer Peter Zoellmann of Klein Radowisk and his wife, Anna Klietz. Our Michael was born in April 1826, by the 1900 census, and he was living in that village in 1859."
N="Susanna's baptism at Gollub, on October 19, 1828, names the farmer Paul Maschke of Klein Radowisk and his wife, Euphrosine Bonk. Our Susanna was a Maschke, and she was living in that village in 1859."
for i,g in(('84',M),('85',M),('86',N),('87',N)):G[i]=[4,g,'']
note('42',("His certificate gives his father only as M. Zoellman.","His certificate gives his father as M. Zoellman, but his baptism says Peter."),("The father of Florentine, named in her baptism in 1859, and also written Zachman.","The father of Florentine, named in her baptism in 1859, and also written Zachman. He was born at Klein Radowisk, West Prussia, at half past seven in the evening on April 14, 1826."),("He was a cottager at Klein Radowisk, West Prussia, with a place of his own.","In 1859 he was a cottager there, with a place of his own."))
note('43',("The mother of Florentine, named in her baptism in 1859.","The mother of Florentine, named in her baptism in 1859. She was born at Klein Radowisk, West Prussia, at one in the morning on October 12, 1828."))
F['FD']['43'][0]='Oct 12, 1828'
row('84')[4]="Michael's father, a farmer at Klein Radowisk, West Prussia. On November 3, 1801, at 21, he married Anna Klietz at Gollub. The book spells him Zellmann there. By an index they had at least four daughters, born between about 1808 and 1823, before Michael in 1826."
row('85')[4]="Michael's mother, a farmer's daughter. She was 20 when she married Peter Zellmann at Gollub on November 3, 1801. By an index they had at least four daughters, born between about 1808 and 1823. By the age she gave at her wedding, she was about 45 when Michael was born."
row('86')[4]="Susanna's father, a farmer at Klein Radowisk, West Prussia. By an index he was also the father of Luise Maschke of that village, who married Michael Timm at Gollub in 1842. In 1859 a Louise Timm was godmother to Susanna's daughter Florentine. If she was Luise, she was the baby's aunt."
row('86')[3]='living 1828'
r=row('87');r[1]='Bonk';r[2]='Euphrosine Bonk';r[3]='living 1828';r[4]="Susanna's mother. By an index she and Paul Maschke were also the parents of Luise Maschke of Klein Radowisk, born about 1822. The index spells her name Bunk. The church book has Bonk. When Susanna was baptized, one godmother was a Maria Schmelzer, born Bonk."
F['TR']['86']['w']='Farming'
W="The page for November 5, 1837, the date in the family tree, has no Kleinert, by Tim's search. "
G['92'][0]=G['93'][0]=3
for i in('92','93'):
    G[i][1]+=" "+W.strip();G[i][2]="Frederick's marriage to Rosine Schauer, about 1861, perhaps at Vandsburg, naming his parents or giving his full name."
    n=row(i)[4];assert n.startswith('Possibly Frederick');row(i)[4]=n.replace('Possibly','Probably',1)
note('46',("and he may be the same man.","and he was probably the same man."))
q='1837-11-15-birth-gottfried-kleinert';x=next(r for r in R if r['file']==q+'.jpg')
def sub(k,a,b):assert x[k].count(a)==1,a;x[k]=x[k].replace(a,b)
sub('text',"So Gottfried may be our Frederick.","So Gottfried was probably our Frederick.")
sub('unsure',"The tree gives November 5, 1837 for Frederick, and we haven't seen the page for that day.","The tree gives November 5, 1837 for Frederick. Tim looked at the pages for that day and found no Kleinert, so the 5 is probably a slip for 15.")
# --- parishes
key={v[0]:c for c,v in F['Q'].items()}
def src(f):return key[next(r for r in R if r['file']==f+'.jpg')['source']]
def pp(i,what,date,sure,k,n=''):
    y=dict(id=i,what=what,date=date,sure=sure,source=k)
    if n:y['note']=n
    return y
par={x['id']:x for x in P_}
g=par['gollub'];g['books'].append(dict(name='Baptisms, 1825 to 1829',where='Archion',url=U,read='part'))
g['people']+=[pp('42','baptized','1826-04-14','proven',K[0]),pp('84','had a child baptized','1826-04-14','proven',K[0],'Michael.'),pp('85','had a child baptized','1826-04-14','proven',K[0],'Michael.'),pp('43','baptized','1828-10-19','proven',K[1]),pp('86','had a child baptized','1828-10-19','proven',K[1],'Susanna.'),pp('87','had a child baptized','1828-10-19','proven',K[1],'Susanna.')]
for y in par['vandsburg']['people']:
    if y['id']=='46':y.update(sure='probable',note='If Gottfried Kleinert is our Frederick, as we think.')
j,h,m,ar,al=[src(f) for f in('1937-08-10-obituary-john-g-arnold','1955-02-25-obituary-herman-draves','1963-03-26-obituary-matilda-draves','1979-12-31-obituary-arthur-arndt','1981-12-13-obituary-alma-arnold')]
par['zion-bay-city']['people']+=[pp('8','member','1937-08','probable',j,'From his obituary.'),pp('8','buried from','1937-08-12','probable',j)]
par['zion-beaver']['people']+=[pp('18','member','1955-02','probable',h,'From his obituary.'),pp('18','buried from','1955-02-28','probable',h),pp('19','member','1963-03','probable',m,'From her obituary.'),pp('19','buried from','1963-03-28','probable',m)]
par['immanuel-bay-city']['people'].append(pp('10','member','1979-12','probable',ar,'From his obituary. He had moved to Baltimore about seven years before.'))
P_.append(dict(id='faith-bay-city',name='Faith Lutheran Church, Bay City',short='Faith, Bay City',place='Bay City, Michigan, United States',lat=43.5945,lon=-83.8889,precision='town',faith='lutheran',note="The pin is on the town. We haven't looked up the address.",image='',books=[],people=[pp('9','member','1981-12','probable',al,'From her obituary.'),pp('9','buried from','1981-12-15','probable',al)]))
# --- story
old=" So Johann Hapke may have been a cousin of the baby, and Louise Timm an aunt. If that's right, we know the names of all four of Florentine's grandparents. It isn't proven.</p>"
new=" So Johann Hapke may have been a cousin of the baby, and Louise Timm an aunt.</p><p>That was a guess about the grandparents, until two more pages turned up. At half past seven in the evening on April 14, 1826, Peter Zoellmann and Anna Klietz had a son, Michael. At one in the morning on October 12, 1828, Paul Maschke and his wife had a daughter, Susanna. Both fathers were farmers at Klein Radowisk. The mother in the second book is Euphrosine Bonk, not Bunk. And Susanna's godfather was a Hapke, too: Paul, the village tailor.</p><p>So Florentine's four grandparents all have names, and both couples were living in the village where she was born.</p>"
edit('src/old/page.html',(old,new))
A['story']['1859']['docs'][1:1]=['1826-04-14-baptism-michael-zoellmann','1828-10-19-baptism-susanna-maschke']
T['1859']={'k':[{'n':'Peter Zoellmann','id':'84','w':'Anna Klietz','wid':'85','x':'married 1801','k':[{'n':'Michael','id':'42','w':'Susanna Maschke','wid':'43','x':"her parents were Paul Maschke and Euphrosine Bonk",'k':[{'n':'Auguste Florentine','id':'21','x':'born 1859'}]}]}]}
edit('AGENTS.md',("3. Update the note of everyone it touches, the story in `src/old/page.html`, the book, and the open or answered questions.","3. Update the note of everyone it touches, the story in `src/old/page.html`, the book, and the open or answered questions. If the record names a church or parish, even in an obituary, add it and the person to `data/parishes.json`."))
i='ancestry-research-instructions.md';a="Michael Zoellmann's baptism, April 14, 1826, and Susanna Maschke's, October 9, 1828, both at Gollub by the tree; then the Vandsburg baptisms of early November 1837, images 79 and 80."
edit(i,("**Now first,** on Archion before January 22, 2027: "+a,"Michael Zoellmann's and Susanna Maschke's baptisms (1826, 1828) came the same day and prove both sets of parents. **Now first,** on Archion before January 22, 2027: the marriage of Friedrich or Gottfried Kleinert and Rosine Schauer, about 1859 to 1861, and her baptism, October 17, 1839, both at Vandsburg."))
q='research/queue.md';t=open(q,encoding='utf-8').read();a="Vandsburg baptisms of early November 1837, images 79 and 80 (Tim). If there is no Friedrich, Gottfried is very likely ours.";assert t.count(a)==1
open(q,'w',encoding='utf-8').write(t.replace(a,"Tim checked the Vandsburg pages for early November 1837: no Friedrich, so Gottfried is probably ours. His marriage, about 1861, would settle it."))
n='research/runs/2026-12-28-archion/notes.md'
open(n,'a',encoding='utf-8').write("""
## Second zip, the same afternoon
- **Michael Zoellmann's baptism (1826) and Susanna Maschke's (1828)** prove Peter Zoellmann and Anna Klietz (84, 85) and Paul Maschke and Euphrosine Bonk (86, 87). Read blind by a helper, who agreed (`blind2/reading.md`). Susanna was born on October 12, not the tree's October 9.
- **Kleinert:** Tim looked at Vandsburg images 79 and 80 and found no Kleinert. We haven't seen those pages. Johann and Charlotte (92, 93) go to probable.
- **Churches from the day's obituaries** added to the Parishes tab: 8, 9, 10, 18, 19.
- 6 Archion downloads left, by the typed notes.
""")
save();wa(A);wp(P_);wt(T);print('ok',K)
