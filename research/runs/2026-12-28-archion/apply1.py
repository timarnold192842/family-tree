"Tim's Archion and FamilySearch pages of December 28. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
from records import _j
Z='research/runs/2026-12-28-archion/zip/';V='research/runs/2026-12-28-archion/view/'
A,wa=_j('data/app.json');P_,wp=_j('data/parishes.json');T,wt=_j('data/tree_facts.json')
K=free_keys(8)
ARC='Evangelisches Zentralarchiv in Berlin, through Archion. Downloaded by Tim for private use. Ask the archive before publishing it.'
g=lambda n:V+n+'-000.jpg'
def add(n,*a,who,**k):
    record(K[n],*a,**k)
    for i in who:
        e=F['E'].setdefault(i,[1,''])
        if K[n] not in e[1]:e[1]+=K[n]
m=Z+'1895-03-draves-pommerening-marriage-full.jpg';l=Z+'landowsky-draves-marriage-full.jpg'
def spread(f,h0,h1,y0,y1):return [(f,0,h0,.5,h1),(f,0,y0,.5,y1),(f,.495,h0,1,h1),(f,.495,y0,1,y1)]
# --- people first, so records can cite them
for t in('39','78'):
    for s in('E','GR','TR','FD','REC','ST'):F[s].pop(t,None)
    T.pop(t,None)
F['P']=[r for r in F['P'] if str(r[0]) not in('39','78')]
for r in R:
    if '39' in map(str,r['people']):r['people']=[x for x in r['people'] if str(x)!='39']
F['Q']['ZZtmp']=['','']
def new(i,short,full,dates,note,grade,why,settle,born,work=''):
    F['P']=[x for x in F['P'] if x[0]!=i]+[[i,short,full,dates,note,1]];F['P'].sort(key=lambda x:x[0])
    F['E'][str(i)]=[2 if grade>2 else 1,''];F['GR'][str(i)]=[grade,why,settle];t=F['TR'].setdefault(str(i),{});t['b']=born
    if work:t['w']=work
del F['Q']['ZZtmp']
new(39,'Johnka','Amelia Johnka','',"Matilda's mother, by the 1895 return of Matilda's marriage. The name could also be read Johuka or Jahnka. We know nothing else about her. The family's online tree had Wilhelmine Mueller here, but the marriage says otherwise.",3,"The 1895 marriage return gives Amelia Johnka as the bride's mother. The same line has a clerk's mistake in it, the wrong name in the box for her father, so this isn't quite proven.","Matilda's baptism, or the marriage book of Zion Lutheran Church in Beaver Township.",'Germany')
new(85,'Klietz','Anna Klietz','born about 1781',"Possibly Michael's mother. She was 20, a farmer's daughter, when she married Peter Zellmann at Gollub on November 3, 1801. By an index they had at least four daughters, born between about 1808 and 1823. If Michael was theirs, she was about 45 when he was born.",2,"She was the wife of Peter Zoellmann of Klein Radowisk, by the marriage of 1801 and an index of their daughters' marriages. Nothing we've read names Michael as their son.","Michael's baptism, April 14, 1826, naming his parents.",'Poland')
new(86,'Maschke','Paul Maschke','',"Possibly Susanna's father. He lived at Klein Radowisk. An index makes him the father of Luise Maschke, who married Michael Timm there in 1842. In 1859 a Louise Timm was godmother to Susanna's daughter Florentine. If she was Luise, she may have been the baby's aunt.",2,"The same surname and the same small village, and a godmother who was very probably his daughter Luise. No page says that Susanna was his child.","Susanna's baptism, October 9, 1828 by the family tree, naming her parents.",'Poland')
new(87,'Bunk','Euphrosine Bunk','',"Possibly Susanna's mother. An index names her and Paul Maschke as the parents of Luise Maschke of Klein Radowisk, born about 1822.",2,"She was the mother of Luise Maschke, by an index. Luise was very probably the godmother Louise Timm in 1859. No page says that Susanna was her child.","Susanna's baptism, October 9, 1828 by the family tree, naming her parents.",'Poland')
new(92,'Kleinert','Johann Kleinert','living 1837',"Possibly Frederick's father. He was a colonist, a settler with land, in a colony in the parish of Vandsburg, West Prussia. The name of the place is hard to read. On November 15, 1837 he and Charlotte had a son, Gottfried. That's the day Frederick was born, by his death certificate.",2,"The surname, the exact day of birth and the parish all fit. But the baby was baptized Gottfried, not Friedrich. A man named Friedrich Kleinert was his godfather. August Kleinert, who died near Bay City in 1900, had parents called John and Charlotte. He was perhaps Frederick's brother.","The Vandsburg baptisms around November 5, 1837, the date in the family tree. If there's a Friedrich Kleinert there, he is ours and Gottfried isn't.",'Poland','Farming')
new(93,'Musolf','Charlotte Musolf','living 1837',"Possibly Frederick's mother. She was the mother of Gottfried Kleinert, born November 15, 1837. Her name could be read Masolf. On August Kleinert's death certificate his mother is Charlotte too, with a surname that looks like Morauf.",2,"The same as for Johann: the day, the surname and the parish fit Frederick, but the baby was baptized Gottfried.","The Vandsburg baptisms around November 5, 1837, the date in the family tree.",'Poland')
# --- records
add(0,'1895-03-10-marriage-herman-draves-matilda-pommerening','1895-03-10','Herman marries Matilda, and the clerk gets muddled','Marriage record',
 "Herman Draves, 24, a farmer, and Matilda Pommerening, 26, a domestic, got their license on March 7, 1895. Both lived in Beaver Township and were born in Germany. His parents are Fred Draves and Caroline Rosat. Her mother is Amelia Johnka. In the box for her father the clerk wrote \"Caroline Rosat\" again, so we don't learn his name. The right-hand page has the weddings of two couples the wrong way round. Beside Herman and Matilda it says Pinconning, March 7. Beside the Pinconning couple above, it says Beaver, March 10, with Harry Draves as a witness. That one was Herman and Matilda's: her obituary gives March 10 too.",['18','19','36','37','39'],'Beaver Township, Bay County, Michigan',
 '"Michigan, Marriages, 1868-1925", Bay County, quarter ending March 31, 1895, no. 4737','https://www.familysearch.org/ark:/61903/1:1:NQ3S-Q8V',
 parts=spread(m,.058,.10,.258,.365),regions=[('The two couples','Aplin and Mitchell above, Draves and Pommerening below.',1,0,.31,.5,.36),("Herman's mother, and Matilda's",'Caroline Rosat, then Amelia Johnka.',3,.503,.327,.572,.362),('The wedding in Beaver','March 10, 1895, Pastor Max A. Donner, witnesses Harry Draves and Minnie Kraft. It is on the line of the couple above.',3,.6,.272,1,.31)],
 original="[Left page]\n4736. Mar 7 1895. Wm. C. Aplin, 27, W, Pinconning, born Unknown, Laborer, father Unknown.\nLizzie Mitchell, 22, Pinconning, born Columbiaville Mich, Home, father Oliver[?] Le Valley.\n4737. Mar 7 1895. Herman Draves, 24, W, Beaver Bay Co, born Germany, Farmer, father Fred Draves.\nMatilda Pommerening, 26, Beaver Bay Co, born Germany, Domestic, father [the clerk has written] Caroline Rosat.\n\n[Right page]\n[Beside 4736] Mother unknown, 0 [times married before]. Mother Helen[?] Sills, 0. Mar 10 1895, Beaver, Max A. Donner[?], Pastor. Witnesses Harry Draves, Minnie Kraft. Not given in Return.\n[Beside 4737] Mother Caroline Rosat, 0. Mother Amelia Johnka[?], 0. Mar 7 1895, Pinconning, Alex. Danscin[?], Pastor. Witnesses Ed. Bell, Rose Bell, Pinconning.",
 unsure="This is the copy the county sent to the state, not the license or the church book, so the mistakes may be the copyist's. That the two weddings were switched is our reading. Rosat is probably Rezek, as on Caroline's death certificate. Johnka could be Johuka or Jahnka. Matilda was 27, by her obituary, not 26.",who=['18','19','36','37','39'])
add(1,'1904-04-13-marriage-hannah-draves-michael-landowski','1904-04-13',"Herman's sister Hannah marries",'Marriage record',
 "Hannah Draves, 20, born in Germany, married Michael Landowski, a farmer of 23, in Beaver Township on April 13, 1904. Her father was August and her mother Caroline, with a surname that looks like Rezek. In 1955 Herman's obituary named his sister as Mrs. Michael Landowsky, so August was very probably Herman's father too.",['36','37','18'],'Beaver Township, Bay County, Michigan',
 '"Michigan, Marriages, 1868-1925", Bay County, 1904, page 174, no. 9768','https://www.familysearch.org/ark:/61903/1:1:N363-XBD',
 parts=spread(l,.065,.105,.205,.265),
 original="9768. April 2 1904 [license].\nMicheal Landowski, 23, W, Beaver, born Germany, farmer, father Gottlieb, mother Gusta Zelma[?], married before: no.\nHannah Draves, 20, W, Beaver, born Germany, at home, father August, mother Caroline Rezek[?], married before: no.\nApr 13 1904, Beaver. F. A. Ahner, Pastor. Witnesses Kristof Kruger, Beaver; Ferdinand Buchler, Beaver.",
 unsure="Herman's own marriage calls his father Fred. He may have been August Friedrich, or one clerk was wrong. The end of Caroline's surname is hard to read: Rezek, Rezett or Regett.",who=['36','37'])
add(2,'1859-08-21-baptism-florentine-zoellmann','1859-08-21','Auguste Florentine, two in the afternoon','Baptism record',
 "Florentine was born at Klein Radowisk on August 13, 1859, at two in the afternoon, and baptized on August 21. The book calls her Auguste Florentine. Her father was Michael Zoellmann, a cottager who owned his place, and her mother was Susanna, born Maschke. Both were Protestant. The four godparents were all from the village. Two of them were probably family: Johann Hapke and Louise Timm.",['21','42','43','84','86'],'Klein Radowisk, West Prussia, now Małe Radowiska, Poland',
 'Briesen, baptisms 1854 to 1869, image 96, page 91, no. 120. Evangelisches Zentralarchiv in Berlin, Archion','https://www.archion.de/de/viewer/churchRegister/13919',
 parts=[(g('briesen-1859-florentine-zoellmann-taufe-bild96'),.02,.03,.5,.235),(g('briesen-1859-florentine-zoellmann-taufe-bild96'),.485,.03,.96,.285)],
 regions=[('Father','Michael Zoellmann, Eigenkäthner.',0,.375,.19,.485,.225),('Mother','Susanna geb. Maschke.',1,.495,.19,.58,.225),('Godparents','Paul Felske, Johann Hapke, Louise Timm, Helene Maschke.',1,.66,.19,.81,.25)],
 original="120. [Töchter, ehelich] 62.\nTag der Taufe: (21) ein und zwanzigsten August.\nTaufname: Auguste Florentine.\nTag und Stunde der Geburt: (13) dreizehnten August 2 Uhr Nachmittags.\nVater: Michael Zoellmann, Eigenkäthner, evgl.\nMutter: Susanna geb. Maschke, evgl.\nWohnort: Kl. Radowisk.\nTauf-Pathen: Paul Felske, Einsasse in Kl. Radowisk; Jggs. Johann Hapke[?], daselbst; Louise Timm, Käthnerfrau, daselbst; Helene Maschke, Einsassenfrau, daselbst.",
 english="No. 120. Legitimate daughters, no. 62.\nBaptized August 21.\nName: Auguste Florentine.\nBorn August 13 at 2 in the afternoon.\nFather: Michael Zoellmann, cottager with his own place, Protestant.\nMother: Susanna, born Maschke, Protestant.\nHome: Klein Radowisk.\nGodparents: Paul Felske, farmer in Klein Radowisk; Johann Hapke, a bachelor, of the same place; Louise Timm, a cottager's wife, of the same place; Helene Maschke, a farmer's wife, of the same place.",
 unsure="Hapke could be read Stapke. The record doesn't say how any godparent was related to the baby.",licence=ARC,publisher='Archion',who=['21','42','43','84','85','86','87'])
add(3,'1801-11-03-marriage-peter-zellmann-anna-klietz','1801-11-03','Peter Zellmann marries Anna Klietz','Marriage record',
 "Peter Zellmann, a farmer at Klein Radowisk, was 21 and had not been married before. Anna Klietz was 20, a farmer's daughter. They married in the church at Gollub on November 3, 1801. An index has four of their daughters marrying there later, under the name Zoellmann.",['84','85'],'Gollub, West Prussia, now Golub-Dobrzyń, Poland',
 'Gollub country parish, marriages 1792 to 1818, image 27, page 185. Evangelisches Zentralarchiv in Berlin, Archion','https://www.archion.de/de/viewer/churchRegister/245636',
 parts=[(g('gollub-1801-zoellmann-klietz-trauung-bild27'),.505,.383,1,.492)],
 original="Der Jung Gesell Peter Zellmann Bauer in Kl. Radowisk ist mit seiner verlobten Braut der Jungfer Anna Klietz Bauers Tochter aus Kl.[?] Wallicz[?] den dritten [blot] Ein Tausend Achthundert und Ein /: d. 3 November 1801 :/ in der hiesigen Kirche copuliret worden.\n[Margin] Der Bräutigam ist 21 Jahr und die Braut 20 Jahr.",
 english="The bachelor Peter Zellmann, farmer in Klein Radowisk, was married to his betrothed, the maiden Anna Klietz, a farmer's daughter from Klein[?] Wallitz, on the third of November, one thousand eight hundred and one, in the church here.\n[Margin] The groom is 21 and the bride 20.",
 unsure="It doesn't name either one's parents. The village before Wallitz could be Klein or something else. The family tree has Peter born on September 4, 1781, which would make him 20, not 21.",licence=ARC,publisher='Archion',who=['84','85'])
add(4,'1801-07-14-burial-peter-zellmann','1801-07-14','Peter Zellmann, widower','Burial record',
 "An older Peter Zellmann, a widower and a farmer at Klein Radowisk, died on July 12, 1801 of a wasting disease of the lungs, probably tuberculosis. He was buried in the village two days later. In November a young Peter Zellmann, a farmer in the same village, got married. They were very likely father and son, but neither page says so.",['168','84'],'Klein Radowisk, West Prussia, now Małe Radowiska, Poland',
 'Gollub country parish, burials 1801 to 1815, image 9, page 206, no. 48. Evangelisches Zentralarchiv in Berlin, Archion','https://www.archion.de/de/viewer/churchRegister/245656',
 parts=[(g('gollub-1801-peter-zoellmann-bestattung-bild9'),.045,.628,.515,.745)],
 original="Kl. Radowisk. 48. Wittwer Peter Zellmann Bauer in Kl. Radowisk ist den Zwölften Julii Ein Tausend Acht hundert und Eins /: d. 12 Julii 1801 :/ nach einem Alter von 53[?] Jahr an der Lungen[blot]sucht verstorben und d. 14t ej. in Kl. Radowisk begraben worden.\n[Margin] Pag 439. No 2. Lungensucht. [One word not read.]",
 english="Klein Radowisk. No. 48. The widower Peter Zellmann, farmer in Klein Radowisk, died on the twelfth of July, one thousand eight hundred and one, at the age of 53[?], of consumption of the lungs, and was buried on the 14th of the same month in Klein Radowisk.",
 unsure="His age is badly written. It could be 53 or 57. The family tree has him born in 1744, which fits 57. The start of the word for the disease is blotted, but the margin has Lungen, lungs.",licence=ARC,publisher='Archion',who=['168'])
add(5,'1795-05-01-burial-euphrosina-zellmann','1795-05-01','Euphrosina Zellmann, born Nass','Burial record',
 "Euphrosina, born Nass, was the wife of the farmer Peter Zellmann of Klein Radowisk. She died at six in the morning on April 28, 1795, aged 40, of a wasting disease, probably tuberculosis. Six years later her husband died of a disease like it.",['169','168'],'Klein Radowisk, West Prussia, now Małe Radowiska, Poland',
 'Gollub country parish, burials 1784 to 1800, image 34, page 114, no. 49. Evangelisches Zentralarchiv in Berlin, Archion','https://www.archion.de/de/viewer/churchRegister/245651',
 parts=[(g('gollub-1795-euphrosine-zoellmann-bestattung-bild34'),.02,.298,.505,.40)],
 original="Kl. Radowisk. 49. Fr. Euphrosina Zellmann geb. Naß Ehefrau des [above the line: Bauer aus Kl. Radowisk] Peter Zellmann starb d. 28 April 1795 Morgens 6 Uhr alt 40 Jahr an der Schwindsucht und wurde d. 1 May in Kl. Radowisk begraben.",
 english="Klein Radowisk. No. 49. Mrs. Euphrosina Zellmann, born Nass, wife of Peter Zellmann, farmer from Klein Radowisk, died on April 28, 1795 at 6 in the morning, aged 40, of consumption, and was buried on May 1 in Klein Radowisk.",
 unsure="It doesn't name any children.",licence=ARC,publisher='Archion',who=['169','168'])
add(6,'1837-11-15-birth-gottfried-kleinert','1837-11-15','Gottfried Kleinert, eight in the evening','Baptism record',
 "Gottfried was born on November 15, 1837, at eight in the evening, the son of the colonist Johann Kleinert and his wife, Charlotte. Frederick Kleinert's death certificate gives him the same birthday, to the day. The family tree has him born near \"Vansberg,\" which is probably Vandsburg, and this is the Vandsburg church book. So Gottfried may be our Frederick. The first name is against it. The baby's godfather was a Friedrich Kleinert.",['46','92','93'],'Parish of Vandsburg, West Prussia, now Więcbork, Poland',
 'Vandsburg, baptisms 1834 to 1838, image 81, pages 158 and 159, no. 763. Evangelisches Zentralarchiv in Berlin, Archion','https://www.archion.de/de/viewer/churchRegister/20075',
 parts=[(g('vandsburg-1837-friedrich-kleinert-taufe-bild81'),.05,.06,.51,.20),(g('vandsburg-1837-friedrich-kleinert-taufe-bild81'),.05,.468,.51,.535),(g('vandsburg-1837-friedrich-kleinert-taufe-bild81'),.505,.06,.97,.20),(g('vandsburg-1837-friedrich-kleinert-taufe-bild81'),.505,.468,.97,.535)],
 original="763. November, fünfzehnte, 8 Abends. [Knabe, ehelich.] Ort: Zanszucker[?] Colonie. Täufling: Gottfried. Vater: Johann Kleinert. Mutter: Charlotte Musolf[?]. Stand des Vaters: Kolonist. Pathen: Friedrich Kleinert, Jggsell; Doroth. Kommond[?], Jgfer; Dorothea Schmidt, Frau.",
 english="No. 763. Born November 15, 8 in the evening. A boy, legitimate. Place: Zanszucker[?] Colony. Baptized Gottfried. Father: Johann Kleinert. Mother: Charlotte Musolf[?]. Father's standing: colonist. Godparents: Friedrich Kleinert, bachelor; Dorothea Kommond[?], unmarried; Dorothea Schmidt, a married woman.",
 unsure="Is he ours? The tree gives November 5, 1837 for Frederick, and we haven't seen the page for that day. The mother's surname could be Musolf or Masolf. The name of the colony is hard to read.",licence=ARC,publisher='Archion',who=['46','92','93'])
for i in('85','86','87'):
    if 'ᔙ' not in F['E'][i][1]:F['E'][i][1]+='ᔙ'
F['E']['92'][1]+='ё';F['E']['93'][1]+='ё'
card(K[7],'1900 U.S. census, Merritt Township, Bay County, Michigan, family 286: Charles and Augusta Arndt','National Archives, Internet Archive','1900','https://archive.org/details/12thcensusofpopu701unit/page/n876/mode/1up',['Charles Arndt, 48, a farmer, came in 1872.','His wife, Augusta, 39, was born in August 1860 by this census, and came in 1873. They had been married 25 years.','The Zoellmanns, written "Selwin", are five houses away, and they came in 1873 too.'],['20','21'])
F['E']['21'][1]+=K[7]
# --- notes and grades
def row(i):return next(x for x in F['P'] if str(x[0])==i)
def note(i,*q):
    r=row(i)
    for a,b in q:
        assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b)
G=F['GR']
note('21',("The tree says she was born in West Prussia and married Carl in Bay City in October 1875.","She was baptized Auguste Florentine, so that fits. She was born at Klein Radowisk, West Prussia, on August 13, 1859, at two in the afternoon. The tree says she married Carl in Bay City in October 1875."))
G['21'][1]="In 1910 Arthur, 9, was with Carl and his wife, Augusta, in the first marriage of both. The census gives his relation to Carl only. Florentine was baptized Auguste Florentine. In 1900 Augusta gave her birthday as August 1860, a year off, and lived five houses from Florentine's parents."
note('42',("The father of Florentine, by the family's online tree, and also written Zachman.","The father of Florentine, named in her baptism in 1859, and also written Zachman. He was a cottager at Klein Radowisk, West Prussia, with a place of his own."))
note('43',("The mother of Florentine, by the family's online tree.","The mother of Florentine, named in her baptism in 1859."))
G['42']=[4,"Florentine's baptism, on August 21, 1859, names Michael Zoellmann as her father. The mother is Susanna Maschke, and a couple with those names were the parents of Amalie Schmidt of Bay County, by her death certificate.",""]
G['43']=[4,"Florentine's baptism, on August 21, 1859, names Susanna, born Maschke, as her mother. Amalie Schmidt's death certificate in Bay County names the same couple.",""]
r=row('84');r[3]='born about 1780';r[4]="Possibly Michael's father. He was a farmer at Klein Radowisk, West Prussia. On November 3, 1801, at 21, he married Anna Klietz at Gollub. The book spells him Zellmann. By an index they had at least four daughters, born between about 1808 and 1823. Michael, born in 1826, could be their next child, but no record we've seen says so. In 1859 Michael was living in the same village. The tree has Michael born in another parish, Groß Leistenau. His death certificate calls his father M. Zoellman."
G['84']=[2,"In 1859 Michael lived at Klein Radowisk, the small village where Peter had farmed. By an index, Peter's daughter Anna married a Hapke, and a Johann Hapke was godfather to Michael's daughter. But nothing we've read names Michael as Peter's son, and another Michael Zöllmann was farming nearby in 1878.","Michael's baptism, naming his parents. The online tree dates it April 14, 1826. Try the Gollub book first, then Groß Leistenau, where the tree says he was born."]
F['FD']['84'][1]='' if F['FD'].get('84') else ''
F['FD'].pop('84')
row('168')[4]="Possibly the father of the younger Peter. He was a farmer at Klein Radowisk, and a widower. He died on July 12, 1801, of a lung disease that was probably tuberculosis. His age is written badly, 53 or 57. The birth year, 1744, comes from the family tree."
row('169')[4]="Possibly the mother of the younger Peter. She was the wife of Peter Zellmann, a farmer at Klein Radowisk. She died at six in the morning on April 28, 1795, aged 40, probably of tuberculosis."
for i,w in(('168','father'),('169','mother')):
    F['E'][i][0]=2
    G[i]=[2,"The name, the village and the ages fit. The older Peter was a farmer at Klein Radowisk and died in July 1801, and in November a younger Peter was a farmer there. The family's online tree makes them father and son. Neither page says so.","The younger Peter's baptism, about 1780. The Gollub baptisms that survive start in November 1781, so a will or a farm record may be the best hope."]
    F['TR'].setdefault(i,{})['b']='Poland';F['TR'][i]['c']='Tuberculosis' if any(t.get('c')=='Tuberculosis' for t in F['TR'].values()) else F['TR'][i].get('c','')
F['TR']['168']['w']='Farming';F['TR']['84']['w']='Farming'
note('46',("His son didn't know the names of Frederick's parents.","His son didn't know the names of Frederick's parents. His death certificate says he was born on November 15, 1837. A Gottfried Kleinert was born on that very day in the parish of Vandsburg, West Prussia, and he may be the same man."))
G['37']=[4,"The 1895 return of Herman's marriage names his mother as Caroline Rosat. His sister Hannah's marriage in 1904 and his sister Bertha's death certificate have Caroline Rezek, and Herman gave the details for Caroline's own certificate.",""]
G['36']=[3,"Hannah Draves's marriage in 1904 names her parents as August and Caroline, and Herman's obituary names her husband as his sister's. But Herman's own marriage in 1895 calls his father Fred. He may have been August Friedrich, or a clerk was wrong.","Herman's baptism, or his 1955 death certificate, naming his father."]
note('36',("The father of Herman, by the family's online tree.","Very probably the father of Herman. Herman's sister Hannah named her father as August when she married in 1904. Herman's own marriage calls him Fred, so he may have been August Friedrich."))
F['E']['36'][0]=3
note('19',("But if she came at 16, that was somebody else.","But if she came at 16, that was somebody else. The return of her marriage names her mother as Amelia Johnka. The clerk put the wrong name in the box for her father, so we still don't know his."))
note('38',("but that is probably wrong.","but that is probably wrong. His wife was Wilhelmine, by the tree, and Matilda's marriage names her mother as Amelia."))
G['38'][1]="The return of Matilda's marriage names her mother as Amelia Johnka, and the tree's August had a wife named Wilhelmine. "+G['38'][1]
G['38'][2]="Matilda's baptism, November 1867, or the marriage book of Zion Lutheran Church in Beaver Township, naming her father."
note('74',("His name comes from her death certificate, which says he was born in Germany.","His name comes from her death certificate, which says he was born in Germany.")) if row('74')[4].count("His name comes from her death certificate, which says he was born in Germany.")==1 else None
for i,ev in(('84',[(1801,'radowisk','married')]),('85',[(1801,'radowisk','married')]),('168',[(1801,'radowisk','lived')]),('169',[(1795,'radowisk','lived')]),('86',[(1842,'radowisk','lived')]),('87',[(1842,'radowisk','lived')])):life(i,*ev)
# --- parishes
arc='https://www.archion.de/de/viewer/churchRegister/'
def pp(i,what,date,sure,k,n=''):
    x=dict(id=i,what=what,date=date,sure=sure,source=K[k])
    if n:x['note']=n
    return x
U="West Prussia was Prussian, where the Lutheran and Reformed churches were joined from 1817. "
P_.append(dict(id='briesen',name='Protestant parish of Briesen',short='Briesen',place='Briesen, West Prussia, now Wąbrzeźno, Poland',lat=53.28,lon=18.948,precision='town',faith='united',note=U+'The book says Protestant. The pin is on the town.',image='',books=[dict(name='Baptisms, 1854 to 1869',where='Archion',url=arc+'13919',read='part'),dict(name='Marriages, 1830 to 1889',where='Archion',url=arc+'20678',read='part')],people=[pp('21','baptized','1859-08-21','proven',2),pp('42','had a child baptized','1859-08-21','proven',2,'Auguste Florentine.'),pp('43','had a child baptized','1859-08-21','proven',2,'Auguste Florentine.')]))
P_.append(dict(id='gollub',name='Protestant country parish of Gollub',short='Gollub',place='Gollub, West Prussia, now Golub-Dobrzyń, Poland',lat=53.112,lon=19.054,precision='town',faith='evangelical',note='The pin is on the town. Klein Radowisk is several miles away, and people were buried in the village.',image='',books=[dict(name='Baptisms, from November 1781',where='Archion',url=arc+'13970',read='part'),dict(name='Marriages, 1792 to 1818',where='Archion',url=arc+'245636',read='part'),dict(name='Burials, 1784 to 1800',where='Archion',url=arc+'245651',read='part'),dict(name='Burials, 1801 to 1815',where='Archion',url=arc+'245656',read='part')],people=[pp('84','married','1801-11-03','proven',3),pp('85','married','1801-11-03','proven',3),pp('168','buried from','1801-07-14','proven',4),pp('169','buried from','1795-05-01','proven',5)]))
P_.append(dict(id='vandsburg',name='Protestant parish of Vandsburg',short='Vandsburg',place='Vandsburg, West Prussia, now Więcbork, Poland',lat=53.354,lon=17.492,precision='town',faith='united',note=U+'The pin is on the town.',image='',books=[dict(name='Baptisms, 1834 to 1838',where='Archion',url=arc+'20075',read='part')],people=[pp('46','baptized','1837','possible',6,'Only if Gottfried Kleinert is our Frederick.'),pp('92','had a child baptized','1837','proven',6,'Gottfried.'),pp('93','had a child baptized','1837','proven',6,'Gottfried.')]))
for x in P_:
    if x['id']=='zion-beaver':
        for y in x['people']:
            if y['what']=='married':y.update(sure='probable',source=K[0],note="The return says Beaver, and a pastor. It doesn't name the church.")
# --- stories
s=open('src/old/page.html',encoding='utf-8').read()
q=[("<p>Matilda married Herman Draves in Bay City on March 10, 1895. If that record names Ferdinand, we'll know.</p>","<p>Matilda married Herman Draves on March 10, 1895. The record of it should have settled who her father was. The clerk copied the names out for the state in two lines, Herman's and then hers. In the box for her father he wrote \"Caroline Rosat.\" That was Herman's mother.</p><p>He got the weddings crossed as well. Beside Herman and Matilda it says they were married at Pinconning, and beside a Pinconning couple it says Beaver, with a Harry Draves as witness.</p><p>But her mother's name is there: Amelia Johnka. So the tree's Wilhelmine is out, and probably August with her. We still don't know if Matilda's father was Ferdinand.</p>"),
("and we have a man of 50 on a ship instead.","and for a while we had a man of 50 on a ship instead.")]
for a,b in q:assert s.count(a)==1,a
st='''<article id="story-1859"><b>1859</b><div><h3>Who came to the christening</h3><p>On August 13, 1859, at two in the afternoon, a girl was born at Klein Radowisk, a village in West Prussia that's now in Poland. Eight days later she was baptized Auguste Florentine. Her father, Michael Zoellmann, was a cottager with a place of his own. Her mother was Susanna, born Maschke.</p><p>The pastor wrote down four godparents, all from the village: Paul Felske, Johann Hapke, Louise Timm and Helene Maschke. He didn't say who they were to the baby. But an index of marriages gives some hints.</p><p>In 1827 an Anna Zoellmann of Klein Radowisk had married a Hapke. Her parents were Peter Zoellmann and Anna Klietz. In 1842 a Luise Maschke had married a Timm, and her parents were Paul Maschke and Euphrosine Bunk. So Johann Hapke may have been a cousin of the baby, and Louise Timm an aunt. If that's right, we know the names of all four of Florentine's grandparents. It isn't proven.</p><p>Peter Zoellmann goes back further. He was 21 and already a farmer when he married Anna in November 1801. A widower of the same name, a farmer in the same village, had died that July. He was probably young Peter's father. His wife, Euphrosina, had died in 1795, at 40. The burial book gives nearly the same cause for both, a wasting sickness that was probably tuberculosis.</p><p>Florentine was about 14 when she left for Michigan (story 1873). She was very probably Janet Arndt's grandmother.</p><small>Church books of Briesen and Gollub (in German), Evangelisches Zentralarchiv in Berlin, through <a href="https://www.archion.de/de/viewer/churchRegister/13919">Archion</a>. The marriages of 1827 and 1842 are from an index, and we haven't seen the pages</small></div></article>
'''
q.append(('<article id="story-1860">',st+'<article id="story-1860">'))
A['story']['1859']={'docs':['1859-08-21-baptism-florentine-zoellmann','1801-11-03-marriage-peter-zellmann-anna-klietz','1801-07-14-burial-peter-zellmann','1795-05-01-burial-euphrosina-zellmann']}
A['story']['1890a']['docs'].insert(0,'1895-03-10-marriage-herman-draves-matilda-pommerening')
for i in('21','42','43','84','85','86','87','168','169'):F['ST'].setdefault(i,[]).append(1859)
F['ST'].setdefault('39',[]).append('1890a')
edit('src/old/page.html',*q)
edit('src/book.md',("But August's Matilda was 17 in 1880 and ours was 12, so she was probably somebody else's daughter.","But August's Matilda was 17 in 1880 and ours was 12. And when ours married, her mother was written down as [[39|Amelia Johnka]], not August's wife. So she was probably somebody else's daughter."))
edit('scripts/test.py',(".st').count()==91",".st').count()==92"))
save();wa(A);wp(P_);wt(T);print('ok',K)
