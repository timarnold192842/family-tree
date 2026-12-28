"The Vandsburg pages of October 1839: a Rose Schauer who isn't ours, and the Schlieps. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
from records import _j
P_,wp=_j('data/parishes.json');K=free_keys(2);Z='research/runs/2026-12-28-archion/schauer/'
ARC='Evangelisches Zentralarchiv in Berlin, through Archion. Downloaded by Tim for private use. Ask the archive before publishing it.'
U='https://www.archion.de/de/viewer/churchRegister/20078';PL='Parish of Vandsburg, West Prussia, now Więcbork, Poland'
a=Z+'i33-000.jpg';b=Z+'i34-000.jpg'
record(K[0],'1839-10-06-baptism-another-rose-schauer','1839-10-06',"Another Rose Schauer, who isn't ours",'Baptism record',
 "This Rose Schauer was born in the colony at Zakrzewke on September 26, 1839, three weeks before our Rosa's birthday. Her parents were David Schauer, the village head, and Wilhelmine Beyer. She can't be our Rosa. Somebody added in pencil that she died on September 12, 1841, two weeks before she would have turned two. Rosa's parents were George and Louise. But the page shows that Schauers were living at Zakrzewke, the village where our Frederick was probably born.",['47'],PL,
 'Vandsburg, baptisms 1838 to 1845, image 33, pages 62 and 63, no. 289. Evangelisches Zentralarchiv in Berlin, Archion',U,
 parts=[(a,.042,.09,.97,.235),(a,.042,.578,.97,.66)],licence=ARC,publisher='Archion',
 original="289. September, sechs u zwanzig, 10 früh. [Mädchen, ehelich.] Ort: Zakrzewker Colonie. Tag der Taufe: do [6. October]. Täufling: Rose. [Mit Bleistift:] + 12/9 41. Geistlicher: do [Heller]. Vater: David Schauer. Mutter: Wilhelmine Beyer. Religion: do [evangelisch]. Stand des Vaters: Schulz. Pathen: Daniel Wegner, Jggsell; Dorothea Marx, Jgfr; Louise Schmidt, Frau.",
 english="No. 289. Born September 26, 10 in the morning. A girl, legitimate. Place: Zakrzewke Colony. Baptized October 6 as Rose. [In pencil:] Died September 12, 1841. Pastor: Heller. Father: David Schauer. Mother: Wilhelmine Beyer. Religion: Protestant. Father's standing: village head. Godparents: Daniel Wegner, bachelor; Dorothea Marx, unmarried; Louise Schmidt, a married woman.",
 unsure="We don't know if David was related to our George Schauer. Rosa's own baptism isn't on this page or the next.")
record(K[1],'1839-10-27-baptism-schlieps-of-schoenwald','1839-10-27','Schlieps at Schönwald','Baptism record',
 "Two babies from Schönwald, born a day apart in October 1839. Carl Friedrich Samuel was the son of the colonist Christian Schliep, and a David Schliep was his godfather. Carl Gottlieb's mother was Luise Schliep, the wife of Michael Weinkauf. Rosa's mother was a Louise too, and her last name may have been Schliep. She wasn't this one: Carl Gottlieb was born four days before Rosa. So the name was in this parish when Rosa was born. We don't know if any of these people were family.",['95'],PL,
 'Vandsburg, baptisms 1838 to 1845, image 34, pages 64 and 65, nos. 295 and 297. Evangelisches Zentralarchiv in Berlin, Archion',U,
 parts=[(b,.042,.09,.97,.235),(b,.042,.298,.97,.373),(b,.042,.436,.97,.514)],licence=ARC,publisher='Archion',
 original="295. October, vierzehnte, 2 Nachmittag. [Knabe, ehelich.] Ort: Schönwald. Tag der Taufe: 22. October. Täufling: Carl Friedrich Samuel. Vater: Christian Schliep. Mutter: Anne Elis. Krüger. Stand des Vaters: Kolonist. Pathen: David Schliep, Kolonist; Friedrich Kisor[?], do; Louise Krüger, Jgfr.\n297. October, dreizehnte, 2 früh. [Knabe, ehelich.] Ort: Schönwald. Tag der Taufe: do [27. October]. Täufling: Carl Gottlieb. Vater: Michael Weinkauf. Mutter: Luise Schliep. Stand des Vaters: Kolonist. Pathen: Johann Nimz, Jggsell; Louise Krüger, Jgfr; Friedrich Bethke, Kolonist.",
 english="No. 295. Born October 14, 2 in the afternoon. A boy, legitimate. Place: Schönwald. Baptized October 22 as Carl Friedrich Samuel. Father: Christian Schliep. Mother: Anne Elisabeth Krüger. Father's standing: colonist. Godparents: David Schliep, colonist; Friedrich Kisor[?], the same; Louise Krüger, unmarried.\nNo. 297. Born October 13, 2 in the morning. A boy, legitimate. Place: Schönwald. Baptized October 27 as Carl Gottlieb. Father: Michael Weinkauf. Mother: Luise Schliep. Father's standing: colonist. Godparents: Johann Nimz, bachelor; Louise Krüger, unmarried; Friedrich Bethke, colonist.",
 unsure="The godfather Kisor is hard to read.")
for i,k in(('47',K[0]),('94',K[0]),('95',K[1])):F['E'][i][1]+=k
row=lambda i:next(x for x in F['P'] if str(x[0])==i)
def note(i,x,y):r=row(i);assert r[4].count(x)==1,x;r[4]=r[4].replace(x,y)
note('47',"though the spelling wanders. ","though the spelling wanders. By that same certificate she was born on October 17, 1839, and married at 22, so in 1861 or 1862. A Rose Schauer born in the parish of Vandsburg in September 1839 was somebody else. She died before she was two. ")
note('94',"No George Schauer is on it.","No George Schauer is on it. Schauers were still in the parish in 1839, some of them at Zakrzewke, where Frederick was probably born. We haven't found George there yet.")
note('95',"with a son of seven.","with a son of seven. In 1839 there were Schlieps at Schönwald, in that parish. One was a Luise, but she was Michael Weinkauf's wife and had a son four days before Rosa was born.")
for i in('92','93'):
    g=F['GR'][i];assert g[2].count("about 1861,")==1;g[2]=g[2].replace("about 1861,","probably between October 1861 and October 1862,")
for x in P_:
    if x['id']=='vandsburg':
        x['books']+=[dict(name='Baptisms, 1838 to 1845',where='Archion',url=U,read='part'),dict(name='Marriages, 1852 to 1874',where='Archion',url='https://www.archion.de/de/viewer/churchRegister/20111',read='part')]
save();wp(P_)
edit('ancestry-research-instructions.md',
 ("the marriage of Friedrich or Gottfried Kleinert and Rosine Schauer, about 1859 to 1861, and her baptism, October 17, 1839, both at Vandsburg. Look at Zakrzewke first: a Schauer couple lived there in 1837.",
  "the marriage of Friedrich or Gottfried Kleinert and Rosine Schauer, in [Vandsburg, marriages 1852 to 1874](https://www.archion.de/de/viewer/churchRegister/20111). Her death certificate says she married at 22, so between October 17, 1861 and October 16, 1862. **Start at image 74 or so and go on through 1862.** Images 55 to 75 (1860 to 1861) were looked at quickly and showed neither name. Her baptism isn't on images 33 to 35 of [Vandsburg, baptisms 1838 to 1845](https://www.archion.de/de/viewer/churchRegister/20078) (births September 20 to November 14, 1839). The Rose Schauer there died in 1841."),
 ("Gollub (the marriage of Michael Zoellmann and Susanna Maschke, 1851)","Gollub (the marriage of Michael Zoellmann and Susanna Maschke, 1851, in [marriages 1843 to 1875](https://www.archion.de/de/viewer/churchRegister/245648): still to read are early 1851, the lower rows of images 53 to 56, and 1852)"))
edit('research/queue.md',("His marriage, about 1861, would settle it.","His marriage would settle it, probably between October 1861 and October 1862, since Rosa married at 22. Tim looked through 1860 and 1861 quickly and saw neither name; 1862 hasn't been read. Rosa's baptism isn't on the Vandsburg pages for October 1839."))
edit('family-tree-plan-2026-12-23.md',("- Churches named in the day's obituaries are on the Parishes tab now.","- **Vandsburg, October 1839:** Rosa Schauer (47) isn't there. The Rose Schauer born September 26 died in 1841, so she's ruled out. Rosa married at 22, so look for the wedding between October 1861 and October 1862.\n- Churches named in the day's obituaries are on the Parishes tab now."))
n=open('research/runs/2026-12-28-archion/notes.md','a',encoding='utf-8');n.write("""
## Third zip, the same afternoon: Vandsburg, 1839
- **Rosa Schauer's baptism wasn't found.** I read images 33 and 34 before the typed notes. We don't have image 35: that one is by the typed notes only.
- **Rose Schauer, no. 289, is ruled out.** Pencil under her name: + 12/9 41. The typed notes read it the same way. No blind helper was used.
- **Schlieps at Schönwald** (nos. 295, 297): Christian, David and Luise, wife of Michael Weinkauf.
- **Where we differ from the typed notes:** no. 296, the mother is Bohm, not Krohn. No. 300, the father looks like Erdmann Kremm or Knamm, not Radmann. Neither matters to us.
- **The Kleinert marriage** wasn't seen in images 55 to 75, a quick look. Rosa married at 22, so 1862 is the year to read next. 1859 is too early, if her age is right.
- **Zoellmann and Maschke, Gollub, about 1851:** not seen. Partly read.
- Downloads left, by the typed notes: 3 on the month's pass and 10 on a top-up.
""");n.close();print(K,'ok')
