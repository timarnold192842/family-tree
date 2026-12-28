"James M. Yarborough with Elizabeth and Angelina, 1850; William Crow as a lead for Peter. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-28-overnight/south/'
k=free_keys(1)
record(k[0],'1850-census-abbeville-james-yarborough','1850','The two granddaughters, at home with their father','Census',
 "James M. Yarborough was a miller of 34 in Abbeville District, South Carolina. Elizabeth, 13 or 15, and Angelina, 11, are in his house. In his will of 1852 our Henry names a son-in-law, James Madison Yarborough, and his girls, Angeline and Elizabeth, so this is probably that family. Mary A., 22, is too young to be their mother. Henry's daughter Mary had died by 1852, and this was probably a second wife. The three youngest children are all 2.",
 ['k204'],'Abbeville District, South Carolina','1850 U.S. census, Abbeville District, South Carolina, dwelling 165. National Archives','https://archive.org/details/populationschedu0848unix/page/n25',
 [(D+'1850-abbeville-sc-census-james-m-yarborough-angelina-crop.jpg',0,0,1,1)],
 [('James M. Yarborough','34, a miller.',0,.17,.01,.99,.13),('Elizabeth and Angelina','13 or 15, and 11.',0,.17,.27,.72,.54)],
 original="165 | James M Yarborough | 34 | M | Miller\nMary A Yarborough | 22 | F\nElizabeth \" | 13 [or 15] | F\nAngelina \" | 11 | F\nMartha | 2 | F\nJohn M [?] | 2 | M\nSarah S [?] | 2 | F\n[A bracket joins the last two.]",
 unsure="The 1850 census doesn't say how people were related. The will does that. Elizabeth's age could be 13 or 15, and the last two names are hard to read.",
 licence='U.S. census. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, on the Internet Archive',width=1900)
rec={r['file'][:-4]:r for r in R}
r=rec['1840-census-abbeville-yarbrough'];a="We also thought the Elizabeth of 18 at Henry's in 1850 might be J. M.'s daughter, and she'd have been 8 here."
assert r['unsure'].count(a)==1
r['unsure']=r['unsure'].replace(a,"The Elizabeth of 18 at Henry's in 1850 probably wasn't J. M.'s daughter. A younger Elizabeth was with a James M. Yarborough in Abbeville that year.")
def note(i,a,b):
    for x in F['KP']:
        if x[0]==i:assert x[4].count(a)==1,(i,a);x[4]=x[4].replace(a,b);return
    raise SystemExit(i)
note('k204',"Mary's husband was a Yarborough too, James Madison Yarborough.","Mary's husband was a Yarborough too, James Madison Yarborough. He was probably the miller in Abbeville in 1850 with an Elizabeth and an Angelina, the names of the two granddaughters in the will.")
hab=[s['key'] for s in S if s.get('doc')=='1830-census-habersham-countryman'];assert len(hab)==1,hab
note('k202',"He may be the same man.","He may be the same man. We don't know who his father was. One lead is William Crow, who was four lines above Andrew Countryman in the 1830 census of Habersham County, with a man of 20 to 29 in the house. The census doesn't name the young man.")
F['E']['k204'][1]+=k[0]
if hab[0] not in F['E']['k202'][1]:F['E']['k202'][1]+=hab[0]
save()
edit('src/old/page.html',("Her two girls, Angeline and Elizabeth, were to have $700 between them, and it was to be raised by selling property.","Her two girls, Angeline and Elizabeth, were to have $700 between them, and it was to be raised by selling property. In 1850 they were probably still in South Carolina, in the house of James M. Yarborough, a miller. The woman there was 22, too young to be their mother."))
p='data/app.json';raw=open(p,encoding='utf-8').read();j=json.loads(raw)
d='"1860-01-09-guardian-angeline-yarborough"';assert raw.count(d)==1
raw=raw.replace(d,d+',\n    "1850-census-abbeville-james-yarborough"');json.loads(raw);open(p,'w',encoding='utf-8').write(raw)
print(k,hab)
