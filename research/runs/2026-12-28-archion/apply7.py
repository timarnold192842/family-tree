"Michael Zoellmann and Susanna Maschke's wedding, 1851, and Tim's searches that found nothing. Run once."
import sys,re;sys.path.insert(0,'scripts')
from records import *
from records import _j
A,wa=_j('data/app.json');P_,wp=_j('data/parishes.json');T,wt=_j('data/story_trees.json')
k=free_keys(1)[0];Z='research/runs/2026-12-28-archion/wedding/archion-gollub-1851-';id='1851-06-15-marriage-zoellmann-maschke'
U='https://www.archion.de/de/viewer/churchRegister/245648'
record(k,id,'1851-06-15','Michael Zoellmann marries Susanna Maschke','Marriage record',
 "Michael and Susanna were married at Gollub on June 15, 1851. Both came from Klein Radowisk. He was 25 and a farmer. His father, Peter, had died, and his mother gave her consent. Her parents were both living and gave theirs. Her father, Paul Maschke, was an Altsitzer, a farmer who had handed on his farm and kept the right to live there. The banns were read three times, from May 25 on. The pastor, Wahl, came from Gross Leistenau. The book spells the groom Zellmann.",
 ['42','43','84','85','86','87'],'Gollub, West Prussia, now Golub-Dobrzyń, Poland',
 'Gollub country parish, marriages 1843 to 1875, image 54, pages 198 and 199, no. 15 of 1851. Evangelisches Zentralarchiv in Berlin, Archion',U,
 parts=[(Z+'trauung-bild54-header-crop.jpg',.02,.1,.95,.87),(Z+'zoellmann-maschke-trauung-bild54-crop.jpg',.02,.06,.95,.82)],
 licence='Evangelisches Zentralarchiv in Berlin, through Archion. Downloaded by Tim for private use. Ask the archive before publishing it.',publisher='Archion',
 original="Getraut sind im Jahre 1851, Ein Tausend Achthundert ein und fünfzig, vom 13ten Mai bis zum 15t. Juni.\n15. Kl. Radowisk. [Darunter, zwei unleserliche Wörter.]\nTag und Ort der Trauung: am 15t. fünfzehnten Juni zu Gollub.\nBräutigam: Michael Zellmann, Ackerwirth zu Kl. Radowisk, des verstorbenen Peter Zellmann und der Anna geb. Klietz ehelicher Sohn zu Kl. Radowisk. Ledigen Standes. 25 [Jahr]. evang.\nBraut: Susanne Maschke, des Altsitzers Paul Maschke und der Euphrosine geb. Bunk eheliche Tochter zu Kl. Radowisk. Ledigen Standes. 20 [Jahr]. evang.\nGenehmigung: des Bräutigams, der Mutter; der Braut, der Aeltern.\nAufgebot des Bräutigams und der Braut: zu Gollub am Dom. Rogate, Exaudi und Pfingsten, als am 25t. Mai, 1t. und 9t. Juni.\nPfarrer: Wahl aus Gr. Leistenau.\nBemerkungen: [Männer über 30 und unter 45 Jahren mit Frauen unter 30:] 1.",
 english="Married in the year 1851, one thousand eight hundred and fifty-one, from May 13 to June 15.\nNo. 15. Klein Radowisk. [Under it, two words we can't read.]\nDay and place of the wedding: on the 15th, fifteenth, of June at Gollub.\nGroom: Michael Zellmann, farmer at Klein Radowisk, legitimate son of the late Peter Zellmann and of Anna, born Klietz, at Klein Radowisk. Single. 25 years old. Protestant.\nBride: Susanne Maschke, legitimate daughter of the retired farmer Paul Maschke and of Euphrosine, born Bunk, at Klein Radowisk. Single. 20 years old. Protestant.\nConsent: for the groom, his mother; for the bride, her parents.\nBanns for both: at Gollub on the Sundays Rogate and Exaudi and at Pentecost, that is, on May 25, June 1 and June 9.\nPastor: Wahl, of Gross Leistenau.\nRemarks: [Men over 30 and under 45 with women under 30:] 1.",
 unsure="Susanna is down as 20. By her baptism she was 22. The pastor put his tally mark under men over 30, but Michael was 25, and the couples above are marked the same way. Pentecost was June 8 that year, so June 9 was the Monday. Two small words under the village name can't be read. Her mother is Bunk here and Bonk in Susanna's baptism.")
for i in('42','43','84','85','86','87'):F['E'][i][1]+=k
row=lambda i:next(x for x in F['P'] if str(x[0])==i)
def note(i,*q):
    r=row(i)
    for a,b in q:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b)
G=F['GR']
note('42',("In 1859 he was a cottager there, with a place of his own.","He was a farmer there when he married Susanna Maschke at Gollub on June 15, 1851. In 1859 the pastor called him a cottager, with a place of his own."))
note('43',("The tree says she and Michael married in Gollub, West Prussia, in 1851, and died within a week of each other in January 1910.","She married Michael at Gollub on June 15, 1851. The marriage book makes her 20, but by her baptism she was 22. The tree says they died within a week of each other in January 1910."))
note('84',("before Michael in 1826.","before Michael in 1826. He had died by the time Michael married, in June 1851."))
note('85',("about 45 when Michael was born.","about 45 when Michael was born. In 1851, a widow, she gave her consent to his marriage."))
note('86',("a farmer at Klein Radowisk, West Prussia. By","a farmer at Klein Radowisk, West Prussia. By Susanna's wedding in 1851 he had handed on his farm and kept the right to live there. By"))
note('87',("The index spells her name Bunk. The church book has Bonk.","The index spells her name Bunk, and so does Susanna's marriage record. Susanna's baptism has Bonk. She was still living when Susanna married, in 1851."))
row('85')[3]='about 1781 – after 1851' if 0 else row('85')[3]
row('86')[3]=row('87')[3]='living 1851'
for i in('84','85'):G[i][1]+=" Michael's marriage record of 1851 names both of them as his parents too."
for i in('86','87'):G[i][1]+=" Susanna's marriage to Michael Zoellmann in 1851 names both of them as her parents too."
for i in('42','43'):G[i][1]+=" Michael and Susanna's marriage record, from Gollub in 1851, survives too."
for i in('85','86','87'):L[i]['only'].append([1851,'radowisk','lived'])
# Kleinert: what Tim's searches didn't find
for i in('92','93'):
    G[i][1]+=" Tim also looked for two more records at Vandsburg and found neither: Frederick's marriage, in 1859 and from October 1861 to December 1862, and August Kleinert's baptism in 1842."
    G[i][2]="The baptism of one of Frederick's children in Prussia, such as William, born March 29, 1872, giving Frederick's full name and village. Or his marriage to Rosine Schauer, naming his parents."
note('47',("married at 22, so in 1861 or 1862. ","married at 22, so in 1861 or 1862. Tim didn't find the wedding in the Vandsburg book for those months, or in 1859. "))
for x in P_:
    if x['id']=='gollub':
        x['books'].append(dict(name='Marriages, 1843 to 1875',where='Archion',url=U,read='part'))
        for i in('42','43'):x['people'].append(dict(id=i,what='married',date='1851-06-15',sure='proven',source=k))
d=A['story']['1859']['docs'];d.append(id)
def walk(n):
    if n.get('id')=='42':n['x']='married 1851; her parents were Paul Maschke and Euphrosine Bonk'
    for c in n.get('k',[]):walk(c)
walk(T['1859'])
save();wa(A);wp(P_);wt(T)
edit('src/old/page.html',("On Susanna's page the mother is Euphrosine Bonk, not Bunk as in the index. And Susanna's godfather was a Hapke, too: Paul, a tailor in the village.</p>",
"On Susanna's page the mother is Euphrosine Bonk, not Bunk as in the index. And Susanna's godfather was a Hapke, too: Paul, a tailor in the village.</p><p>Then the wedding turned up. Michael and Susanna were married at Gollub on Sunday, June 15, 1851. He was 25 and a farmer. She was 22, though the pastor wrote 20. Michael's father had died, so his mother gave consent. Both of Susanna's parents were still living, and gave theirs. Her father was an Altsitzer by then: a farmer who had handed on his farm and kept the right to live there.</p>"))
Q='ancestry-research-instructions.md';s=open(Q,encoding='utf-8').read()
a=s.index("**Now first,** on Archion before January 22, 2027:");b=s.index("**After those:**",a)
s=s[:a]+"""Their marriage, June 15, 1851, came that evening. **Now first,** on Archion before January 22, 2027 (2 downloads left): a baptism of one of Frederick Kleinert's children in Prussia. William was born March 29, 1872, August about 1874 and Mina about 1870. Try Vandsburg, if its baptisms for those years are there. The entry should give the father's full name, so it could show whether Frederick was Gottfried, and the village. Then the same villages' neighboring parishes, for the marriage of Friedrich or Gottfried Kleinert and Rosine Schauer. **Not found at Vandsburg, by Tim's search:** that marriage in October 1861 to December 1862, or in 1859 (images 52 to 54); 1860 to September 1861 was only looked at quickly. August Kleinert's baptism, late July to October 1842 (nos. 953 to 998). Rosine's baptism in October 1839, images 33 to 35 (the Rose Schauer there died in 1841). """+s[b:]
x=", and Pausa: the marriage of Lorenz Hase and Maria Düntzsch, before 1618 (12306, 12307)."
g=re.search(r"Gollub \(the marriage of Michael Zoellmann.*?and 1852\), Vandsburg \(Kleinert and Schauer\)"+re.escape(x),s);assert g
s=s[:g.start()]+"Vandsburg (Kleinert, see above). **Pausa isn't on Archion,** by Tim's search, so the marriage of Lorenz Hase and Maria Düntzsch, before 1618 (12306, 12307), means asking the parish or the church archive."+s[g.end():]
open(Q,'w',encoding='utf-8').write(s)
s=open('research/queue.md',encoding='utf-8').read();i=s.index('- [ ] **Q46.');j=s.index('\n',i)
s=s[:i]+"- [ ] **Q46. Gottfried or Friedrich Kleinert (46)?** Tim found no Friedrich at Vandsburg in early November 1837, so Gottfried is probably ours. His marriage isn't there in 1859 or from October 1861 to December 1862, and 1860 to September 1861 was looked at quickly. August Kleinert isn't there in 1842. Next: the baptism of Frederick's son William, March 29, 1872."+s[j:]
open('research/queue.md','w',encoding='utf-8').write(s)
edit('family-tree-plan-2026-12-23.md',("- Churches named in the day's obituaries are on the Parishes tab now.","- **Evening:** Michael Zoellmann and Susanna Maschke's wedding, Gollub, June 15, 1851. It names both sets of parents. Not found: the Kleinert and Schauer wedding at Vandsburg (1859, and October 1861 to December 1862), and August Kleinert's baptism there in 1842. Pausa isn't on Archion.\n- Churches named in the day's obituaries are on the Parishes tab now."))
n=open('research/runs/2026-12-28-archion/notes.md','a',encoding='utf-8');n.write("""
## Fourth zip, that evening: the 1851 wedding
- **Michael Zellmann and Susanne Maschke, Gollub, June 15, 1851, no. 15.** I read it before the typed notes. No blind helper was used. It names both sets of parents, already proven.
- **Where we differ from the typed notes:** the last banns look like June 9, not 8. His status is "ledigen Standes," like hers, not "Junggeselle." Her mother is Bunk here, not Bonk.
- **By the typed notes only, not found:** the Kleinert and Schauer marriage at Vandsburg, October 1861 to December 1862 and 1859 (images 52 to 54); August Kleinert's baptism, late July to October 1842 (nos. 953 to 998). Pausa isn't on Archion.
- **Downloads left: 2.** The "10 of 10" we noted before is for text recognition, not downloads.
""");n.close();print(k,'ok')
