"Fixes from claims-1, a wider picture of the baptism, and the notes. Run once."
import sys,json,re;sys.path.insert(0,'scripts')
from records import *
from records import _j,_image
C=json.load(open('research/runs/2026-12-28-archion/claims-1/claims.json'))
P_,wp=_j('data/parishes.json')
rec={r['file'][:-4]:r for r in R};src={s['key']:s for s in S}
row=lambda i:next(x for x in F['P'] if str(x[0])==i)
def sub(o,k,a,b,n=1):assert o[k].count(a)==n,(a,o[k].count(a));o[k]=o[k].replace(a,b)
page=[];skip=(13,16,24,29,31,36)
for n,c in enumerate(C):
    w,a,b=c['where'],c['now'],c['replace_with']
    if n in skip:continue
    if w.startswith('records.json'):
        i,q=re.match(r'records\.json (\S+), (\w+)',w).groups();sub(rec[i],q,a,b)
    elif w.startswith('sources.json'):
        s=src[w.split()[1].strip(',')];hit=[j for j,x in enumerate(s['facts']) if a in x];assert len(hit)==1,(w,hit);s['facts'][hit[0]]=s['facts'][hit[0]].replace(a,b)
    elif w.startswith('parishes'):
        z=next(x for x in P_ if x['id']=='zion-beaver');i=w.split('person ')[1][:2]
        y=next(y for y in z['people'] if y['id']==i and y['what']=='married');sub(y,'note',a,b)
    elif w.startswith('family.json GR'):
        i=w.split()[2].strip(',');g=F['GR'][i];k=1 if a in g[1] else 2;sub(g,k,a,b)
    elif w.startswith('family.json P'):sub(row(w.split()[2].strip(',')),4,a,b)
    elif w.startswith('story') or w.startswith('page.html'):page.append((a,b))
    else:raise SystemExit(w)
row('39')[4]+=" She stands beside August Pommerening here only because of the tree. We don't think they were a couple."
row('168')[3]='died 1801'
j=[k for k,x in enumerate(src['ᔙ']['facts']) if 'People named Maschke lived in the same village.' in x];assert len(j)==1
src['ᔙ']['facts'][j[0]]=C[24]['replace_with']
for i in('92','93'):F['TR'][i].pop('b')
page.append(('The census says Susanna, who was probably her mother, came in 1873 too.','By the census her mother, Susanna, very likely came in 1873 too.'))
v='research/runs/2026-12-28-archion/view/briesen-1859-florentine-zoellmann-taufe-bild96-000.jpg'
r=rec['1859-08-21-baptism-florentine-zoellmann']
r['regions']=_image('1859-08-21-baptism-florentine-zoellmann',[(v,.02,.03,.5,.265),(v,.485,.03,.96,.285)],[('Father','Michael Zoellmann, Eigenkäthner.',0,.375,.19,.485,.245),('Mother','Susanna geb. Maschke.',1,.495,.19,.58,.225),('Godparents','Paul Felske, Johann Hapke, Louise Timm, Helene Maschke.',1,.66,.19,.81,.25)],1900)
i='ancestry-research-instructions.md';t=open(i,encoding='utf-8').read();m=re.search(r'\*\*Added that morning, now first:\*\*[^\n]*\n',t);assert m
open(i,'w',encoding='utf-8').write(t.replace(m.group(0),"**Found the same day:** Herman and Matilda's marriage return (1895), Hannah Draves Landowski's (1904), Florentine Zoellmann's baptism (1859), the Peter Zellmanns at Gollub (1795, 1801) and a Gottfried Kleinert at Vandsburg (1837). **Now first,** on Archion before January 22, 2027: Michael Zoellmann's baptism, April 14, 1826, and Susanna Maschke's, October 9, 1828, both at Gollub by the tree; then the Vandsburg baptisms of early November 1837, images 79 and 80. **After those:** the marriage book of Zion Lutheran Church, Beaver Township, March 10, 1895, for Matilda's father; Matilda's baptism, November 18, 1867, at a \"Schoenan\"; Johanna Landowsky's death certificate, March 3, 1960.\n"))
save();wp(P_);edit('src/old/page.html',*page)
open('research/runs/2026-12-28-archion/notes.md','w').write('''# Marriage returns and Archion pages, December 28, 2026

Tim's downloads. The zip is in `research/inbox/`. The scans stay out of git: the Archion pages are for private use. I read each entry before opening the typed findings. A helper read all seven again without knowing the names (`blind/reading.md`).

## What it proved
- Michael Zoellmann (42) and Susanna Maschke (43) are the parents of Auguste Florentine, born August 13, 1859. That Carl Arndt's wife Augusta was Florentine still rests on the tree and on good fits.
- Caroline Rezek (37) is Herman's mother.

## What it made likely or possible
- Probable: August Draves (36), though Herman's own return says Fred. Amelia Johnka (39), Matilda's mother, in place of the tree's Wilhelmine Mueller.
- Possible: Peter Zoellmann (84), Anna Klietz (85), Paul Maschke (86), Euphrosine Bunk (87), Peter (168) and Euphrosina (169), Johann Kleinert (92), Charlotte Musolf (93).

## Where the typed findings and we differ
- **Kleinert:** they say ours was born November 5, 1837. That's the tree. His death certificate says November 15, the birthday of the Gottfried on this page.
- **The older Peter's age:** they say 57. It looks most like 53.
- **Caroline in 1904:** they say Rezek. It looks like Rezett.
- **Euphrosina's page** is 114, not 144.
- They call the three Gollub entries proven. The entries are clear, but none names a parent of ours.

## Checked by Tim, not found
Michael and Susanna in the Briesen marriages, late 1858 (images 63 to 65). By the 1900 census they married about 1851. Peter's baptism of September 1781: the earliest Gollub baptisms start in November 1781.

## Next
At the top of `ancestry-research-instructions.md`.
''')
q='research/queue.md';t=open(q,encoding='utf-8').read()
t=t.replace('- [ ] **Q45. Mrs. Michael Landowsky','- [x] **Q45. (Done December 28: Hannah, daughter of August and Caroline.) Mrs. Michael Landowsky')
t+='- [ ] **Q46. Gottfried or Friedrich Kleinert (46)?** Vandsburg baptisms of early November 1837, images 79 and 80 (Tim). If there is no Friedrich, Gottfried is very likely ours. Also August Kleinert, born August 19, 1842: is his mother Charlotte Musolf?\n'
open(q,'w',encoding='utf-8').write(t);print('ok',len(page))
