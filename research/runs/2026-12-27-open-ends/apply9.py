"The Nagler brothers name their mothers, and Luther's word undeutsch. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-27-open-ends/undeutsch-print/';a,b=free_keys(2)
SRC='Georg Buchwald and Heinrich Johannes Scheuffler, "Die in Wittenberg ordinierte Geistlichkeit," Beiträge zur sächsischen Kirchengeschichte, volumes 12 to 14 (1898 to 1900), page '
PD=dict(licence='Printed 1898 to 1900. Public domain.',publisher='Internet Archive',width=1200)
record(a,'1614-11-09-ordination-johannes-nagler','1614-11-09','Johannes Nagler names his parents','Church record',
"When Johannes Nagler became a pastor in 1614, he wrote a short account of his life in Latin. He was born at Pausa on August 15, 1585, a son of Lorenz Nagler and Anna Seusel. He had been called to serve at Lichtenburg by the elector's widow, Hedwig. This is how we know Anna's first name. Johannes was the brother of our Simon Nagler.",
[24628,24629,12314],'Prettin, Saxony',SRC+'143','https://archive.org/details/beitragekirchengeschichte121418981899/page/n352',[(D+'1614-prettin-johannes-nagler-ordained-crop.jpg',0,0,1,1)],
[('His parents','"Patre Laurentio Naglero, matre Anna Seuseliana."',0,.03,.125,.97,.26),('The elector\'s widow','She called him to Lichtenburg.',0,.03,.73,.97,.91)],
unsure="This is a printed copy, made about 1900. It names the mother of Johannes, not of Simon.",
original='Ego Johannes Naglerus Pausensis Variscus natus Anno 1585 die 15. Augusti Patre Laurentio Naglero, matre Anna Seuseliana. ... O. Balduin 9. Nov. 1614.',
english='I, Johannes Nagler of Pausa in the Vogtland, was born in the year 1585 on August 15. My father was Lorenz Nagler, my mother Anna Seusel. ... Ordained by Balduin, November 9, 1614.',**PD)
record(b,'1600-09-01-ordination-georg-nagler','1600-09-01','Georg Nagler, the mayor\'s son','Church record',
"Georg Nagler was born at Pausa in 1566, on the eve of Ascension Day. He says his father was Johannes, the mayor there, and his mother was Anna. He was a schoolmaster at Wilsdruff for eight years and became a pastor at Grumbach, nearby. He was a brother of our Lorenz.",
[49256,49257,24628],'Grumbach, Saxony',SRC+'27','https://archive.org/details/beitragekirchengeschichte121418981899/page/n234',[(D+'1600-grumbach-georg-nagler-ordained-crop.jpg',0,0,1,1)],
[('His parents','"Patre Johanne eius loci consule, matre Anna."',0,.02,.14,.97,.47)],
unsure="This is a printed copy, made about 1900. It names the mother of Georg, not of Lorenz.",
original='Ego Georgius Naglerus Pausensis Variscus natus piis et honestis parentibus patre Johanne eius loci consule, matre Anna, Anno salutis 1566 in uigilia ascensionis ... O. Aeg. Hunnius 1. September 1600.',
english='I, Georg Nagler of Pausa in the Vogtland, was born of godly and honest parents, my father Johannes, mayor of that place, and my mother Anna, in the year of salvation 1566 on the eve of Ascension Day ... Ordained by Aegidius Hunnius, September 1, 1600.',**PD)
def row(i):return next(r for r in F['P'] if r[0]==i)
r=row(24629);x="The page doesn't give her name. The family tree calls her Anna.";assert x in r[4];r[4]=r[4].replace(x,"That page doesn't give her name, but her son Johannes does. In 1614, when he became a pastor, he wrote that his mother was Anna Seusel.")
F['E']['24629']=[3,F['E']['24629'][1]+a]
F['GR']['24629'][1]="In 1614 Simon's brother Johannes named his parents, Lorenz Nagler and Anna Seusel. In 1615 Johannes, Simon and their sister Rebecca divided what \"their father and late mother\" had left, which reads as one mother for all three. We've seen Johannes's statement only in a printed copy, and no page names Anna as Simon's mother."
F['GR']['49258'][1]="In 1588 the Pausa town book calls Lorenz Nagler his son-in-law, three times. In 1614 Lorenz's son Johannes gave his mother's name as Anna Seusel."
F['E']['49258'][1]+=a;F['E']['24628'][1]+=a+b
r=row(49256);x="once mayor of Pausa.";assert x in r[4];r[4]=r[4].replace(x,"once mayor of Pausa. He was a tanner, by a printed list of pastors that includes his son.");F['E']['49256'][1]+=b
person(49257,'','Anna Nagler','living 1566',"Perhaps the mother of Lorenz. She was the wife of Mayor Hans Nagler, and had their son Georg in 1566, on the eve of Ascension Day. Georg became a pastor and wrote down his parents' names in 1600. We don't know the name she was born with.",2,b,2,"In 1600 Lorenz's brother Georg named his parents as Johannes, mayor of Pausa, and Anna. But by the tree Lorenz was born about 12 years before Georg, so he could be from an earlier marriage.","A page that names Lorenz Nagler's mother.",born='Germany')
n=0
for c in S:
    if c['key']=='ᓇ':c['facts'][1]="The daughter isn't named here. The surname is shortened on the page and could be read Seus.";n+=1
assert n==1
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();per=json.loads(raw)
from PIL import Image
im=Image.open(D+'1522-luther-the-word-undeutsch-crop.jpg').convert('RGB');im.save('capture/period/1522-luther-new-testament-undeutsch.jpg',quality=88)
per.append(dict(file='1522-luther-new-testament-undeutsch.jpg',date='1522',title='The word "undeutsch" in Luther\'s Bible',kind='Book page',text="Martin Luther used our surname as a plain word in his New Testament of 1522. In First Corinthians, chapter 14, two people who can't understand each other's speech are \"undeutsch\" to each other. Look for \"vndeutsch\" at the end of the second full line, and again in the third. The family's name turns up in the Vogtland 17 years later.",people=[24576,12288],place='Germany',source='Das Newe Testament, 1522, First Corinthians 14:11. Internet Archive',url='https://archive.org/details/1522-luther-nt/page/n252',licence='Printed in 1522. Public domain.',regions=[],original='So ich nun nicht weiß der stimme deuttung, werde ich vndeutsch sein dem, der da redet, vnd der do redet, wirt mir vndeutsch sein.',english="So if I don't know the meaning of the voice, I'll be undeutsch to the one who speaks, and the one who speaks will be undeutsch to me.",unsure='The spelling suggests this copy was a reprint made in southern Germany. That it explains the surname is a theory.'))
assert {24576,12288}<={r[0] for r in F['P']}
lay=dict(indent=1) if raw[:300].count('\n')>=2 else {}
open(P,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,**lay)+('\n' if raw.endswith('\n') else ''))
edit('src/old/page.html',("Another is that it teased someone whose speech was hard to follow.</p>","Another is that it teased someone whose speech was hard to follow.</p><p>Martin Luther used the word both ways at once. In his New Testament of 1522, two people who can't understand each other are \"vndeutsch\" to each other. An encyclopedia of 1746 was still explaining it: to a German, an Englishman speaking English is <i>undeutsch</i>. That was the everyday word when the first Undeutsches were written down.</p>"))
raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw);app['story']['1539']['docs']=['1522-luther-new-testament-undeutsch']
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
edit('src/book.md',("It may have been a nickname for a newcomer, or for someone whose speech was hard to follow.[^name]","It may have been a nickname for a newcomer, or for someone whose speech was hard to follow.[^name] Luther's New Testament of 1522 uses the word for two people who can't understand each other."))
save()
