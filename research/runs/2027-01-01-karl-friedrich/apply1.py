"Karl Undeutsch's baptism at Teltow, 1875, and Hermann's, 1879: Tim's Archion download of January 1, 2027. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
from records import _j
Z='research/runs/2027-01-01-karl-friedrich/archion/zip/'
P_,wp=_j('data/parishes.json')
K=free_keys(2)
ARC='Landeskirchliches Archiv der Evangelischen Kirche Berlin-Brandenburg-schlesische Oberlausitz, through Archion. Downloaded by Tim for private use. Ask the archive before publishing it.'
URL='https://www.archion.de/de/alle-archive/berlin-/-brandenburg/landeskirchliches-archiv-der-evangelischen-kirche-berlin-brandenburg-schlesische-oberlausitz/kirchenkreis-teltow/teltow'
h=Z+'archion-teltow-1875-taufe-bild104-header-crop.jpg';e=Z+'archion-teltow-1875-karl-undeutsch-taufe-bild104-crop.jpg'
record(K[0],'1875-08-29-baptism-karl-undeutsch','1875-08-29','The butcher\'s son, half past midnight','Baptism',
 "Carl Gustav Alexander Undeutsch was born at Teltow on August 10, 1875, at half past twelve in the night, and baptized on August 29. His father was Alexander Undeutsch, a butcher. His mother was Auguste, born Schenke. The clerk underlined the surname. This is the record that names Karl's parents. Twenty-five years later a locksmith in Erfurt signed for his own son under the same three first names.",
 ['24','48','49'],'Teltow, Brandenburg, Germany','Church book of St. Andreas, Teltow, baptisms 1865 to 1894: 1875, no. 50, pages 56 and 57',URL,
 parts=[(h,0,0,1,1),(e,0,.16,1,.72)],
 regions=[('Karl','Carl Gustav Alexander Undeutsch, born August 10 at half past twelve in the night, legitimate.',1,.04,.18,.29,.70),
          ('His father','Alexander Undeutsch, Schlächter: butcher.',1,.30,.18,.385,.70),('His mother','Auguste, born Schenke.',1,.39,.18,.47,.70),
          ('Teltow, August 29','Where the mother lived and the day of the baptism.',1,.52,.18,.66,.70),('The godparents','Five of them. The first is Otto Faller, who stood for Hermann too in 1880.',1,.75,.18,.90,.72)],
 original='[Kopf:] Geborene und Getaufte im Jahr 1875. No. | Taufnamen des Kindes | Tag und Stunde der Geburt | Ob es ehelich oder unehelich | Vor- und Zunamen des Vaters, auch Stand desselben | Vor- und Zunamen der Mutter | Wohnort der Mutter | Tag der Taufe | Namen des Predigers, der es getauft | Namen der Taufzeugen.\n50. | Carl Gustav Alexander Undeutsch | d. 10t. August, 12½ Uhr früh | ehelich | Alexander Undeutsch, Schlächter | Auguste geb. Schenke | Teltow | d. 29. August | ders. | 1. Herr Otto Faller, 2. " Carl Graßmann, 3. Jgfr. Marie Ebel, 4. " Louise Ruhle, 5. " Marie Welle.',
 english='[Heading:] Born and baptized in the year 1875. No. | Baptismal names of the child | Day and hour of birth | Whether legitimate or not | First name and surname of the father, and his trade | First name and surname of the mother | Where the mother lives | Day of baptism | Name of the minister who baptized | Names of the godparents.\n50. | Carl Gustav Alexander Undeutsch | August 10, at half past twelve in the night | legitimate | Alexander Undeutsch, butcher | Auguste, born Schenke | Teltow | August 29 | the same [minister as above] | 1. Mr. Otto Faller, 2. Mr. Carl Graßmann, 3. Miss Marie Ebel, 4. Miss Louise Ruhle, 5. Miss Marie Welle.',
 unsure="The godparents' surnames are small and faint: Faller, Ebel, Ruhle and Welle are our best reading. The minister is only \"the same\" as in the entry above, which our crop doesn't show. The page says Alexander, not Friedrich: the butcher Friedrich Ludwig Alexander Undeutsch of Teltow went by his third name, as his son Hermann's records show. It doesn't give Auguste's other first name or her age. That the Erfurt locksmith is this child rests on the three first names and the rare surname; no record we hold gives the locksmith's birth date.",
 width=2600,licence=ARC,publisher='Archion')
a=Z+'archion-teltow-1879-fkh-undeutsch-taufe-bild152-row75-left-screenshot.png';b=Z+'archion-teltow-1879-fkh-undeutsch-taufe-bild152-row75-middle-screenshot.png';c=Z+'archion-teltow-1879-fkh-undeutsch-taufe-bild152-row75-right-screenshot.png'
record(K[1],'1880-01-11-baptism-hermann-undeutsch','1880-01-11','The same butcher, another mother','Baptism',
 "Friedrich Karl Hermann Undeutsch was born at Teltow on December 6, 1879, at two in the afternoon, and baptized on January 11, 1880. His father is the same man as Karl's: Alexander Undeutsch, now a master butcher. His mother is Rosalie, born Pisarcz. So Karl and Hermann had one father and two mothers. Otto Faller was a godparent again.",
 ['48'],'Teltow, Brandenburg, Germany','Church book of St. Andreas, Teltow, baptisms 1865 to 1894: 1879, no. 75',URL,
 parts=[(a,0,0,1,1),(b,0,0,1,1),(c,0,0,1,1)],
 regions=[('Hermann','Friedrich, Karl, Hermann Undeutsch, born December 6 at two in the afternoon.',0,.08,.08,.53,.95),('His parents','Alexander Undeutsch, master butcher, and Rosalie, born Pisarcz.',0,.61,.08,.99,.95),
          ('Baptized January 11, 1880','',1,.78,.2,.99,.95),('The godparents','The third is Otto Faller.',2,.23,.05,.80,.95)],
 original='75. | Friedrich, Karl, Hermann Undeutsch | 6. Dec., 2 Uhr Nachm. | dto. | Alexander Undeutsch, Schlächtermstr. | Rosalie, g. Pisarcz | dto. | 11. Jan. 1880 | dto. | 1. Wilh. Bathe, 2. Jul. Hitzig, 3. Otto Faller, 4. Gustav Ebel, 5. Johanna Puhlmann.',
 english='75. | Friedrich, Karl, Hermann Undeutsch | December 6, at 2 in the afternoon | ditto [legitimate] | Alexander Undeutsch, master butcher | Rosalie, born Pisarcz | ditto [Teltow] | January 11, 1880 | ditto [the same minister] | 1. Wilhelm Bathe, 2. Julius Hitzig, 3. Otto Faller, 4. Gustav Ebel, 5. Johanna Puhlmann.',
 unsure="These are three screenshots of one line, taken in the Archion viewer. The page itself was not downloaded, so the heading and the entries above, which the ditto marks point to, are not in our pictures. The first godparent's surname could be Bathe or Bathel. Her surname is Pisarcz here and in 1906, and looks like Pilssarz on the 1883 death record.",
 width=1900,licence=ARC,publisher='Archion')
for i,ks in (('24',K[0]),('48',K[0]+K[1]),('49',K[0])):
    x=F['E'].setdefault(i,[1,''])
    for k in ks:
        if k not in x[1]:x[1]+=k
F['E']['49'][0]=2
F['GR']['48']=[4,"Teltow baptism book, 1875, no. 50: Carl Gustav Alexander Undeutsch, born August 10, 1875, son of Alexander Undeutsch, butcher. The locksmith who signed in Erfurt in 1900 had the same three first names and the same rare surname. Friedrich Ludwig Alexander, master butcher of Teltow, went by Alexander in his son Hermann's records of 1880 and 1906.",'']
F['GR']['49']=[4,"Teltow baptism book, 1875, no. 50 names the mother of Carl Gustav Alexander Undeutsch as Auguste, born Schenke. Her other first name, Pauline, and her birth date are from the online tree only.",'']
def note(i,short,full,dates,text):
    for r in F['P']:
        if str(r[0])==i:r[1],r[2],r[3],r[4]=short or r[1],full or r[2],dates or r[3],text;return
    raise SystemExit('no '+i)
note('24','','','',"Father of Wilhelm. He was born at Teltow, by Berlin, at half past twelve in the night on August 10, 1875, and baptized Carl Gustav Alexander on August 29. His father, Alexander, was a butcher there, and his mother was Auguste, born Schenke. By 1880 his father had a second wife, Rosalie, and a second son, Hermann, so the two boys were half brothers. Karl was not quite eight when his father died. By January 1900 he was a journeyman locksmith at Thalstraße 4 in Erfurt, and by 1923 he was in Gotha. Nothing we hold says who brought him up, or how he came to Erfurt.")
note('48','','','',"The father of Karl. A master butcher, born in Berlin and living in Teltow, where the church book calls him Alexander. Karl was baptized there in August 1875, the son of Alexander and Auguste, born Schenke. Hermann followed in December 1879, with Rosalie, born Pisarcz, as his mother. Friedrich's home in 1883 was Lindenstraße 38. He died at the Charité hospital in Berlin on July 17, 1883, aged 34. His death record names Rosa as his wife and no children.")
note('49','Schenke','','',"Karl's mother. The Teltow baptism book of 1875 calls her Auguste, born Schenke, and her son legitimate. By December 1879 her husband had a son with another wife, Rosalie, so Auguste had very likely died by then. We haven't found her death. Her other first name, Pauline, her birth on February 1, 1854, and the wedding on July 5, 1874 are from the family's online tree only.")
for r in R:
    if r['file']=='1906-07-28-marriage-hermann-undeutsch.jpg':
        r['title']="Karl's half brother gets married"
        r['text']="Hermann Undeutsch, a painter, was born in Teltow on December 6, 1879. His father was the master butcher Alexander Undeutsch, who lived in Teltow and died in Berlin. That's Friedrich Ludwig Alexander, whom the Teltow baptism book of 1875 names as Karl's father too. Hermann's mother was Rosina, who was still living in 1906."
        r['unsure']="This page doesn't name Karl. The two baptisms at Teltow, in 1875 and 1880, show one father and two mothers, so Karl and Hermann were half brothers. Rosina's maiden name could start with a P or a T. Her son's baptism has Rosalie, born Pisarcz, and Friedrich's death record spells it more like Pilssarz."
for x in P_:
    if x['id']=='teltow':
        for bk in x['books']:
            if bk['name'].startswith('Baptisms'):bk['read']='part'
        x['people']+=[dict(id='24',what='baptized',date='1875-08-29',sure='proven',source=K[0]),
                      dict(id='48',what='had a child baptized',date='1875-08-29',sure='proven',source=K[0],note='Karl. And Hermann on January 11, 1880.'),
                      dict(id='49',what='had a child baptized',date='1875-08-29',sure='proven',source=K[0],note='Karl.')]
save();wp(P_)
def rep(p,a,b):
    s=open(p,encoding='utf-8').read();assert s.count(a)==1,(p,a[:40]);open(p,'w',encoding='utf-8').write(s.replace(a,b))
rep('src/book.md',"He was 34. By the family's online tree he left a son, [[24|Karl]], not quite eight. The record names no children.[^d1883]","He was 34. His son [[24|Karl]], baptized at Teltow in August 1875, was not quite eight.[^d1883]")
rep('src/book.md',"[^d1883]: Berlin death register, 1883, no. 2243.","[^d1883]: Berlin death register, 1883, no. 2243. It names no children. Karl's parents are in the Teltow baptism book, 1875, no. 50: Alexander Undeutsch, butcher, and Auguste, born Schenke.")
rep('src/old/page.html',"He left his wife, Rosa, and his son Karl was not quite eight. Karl grew up","He left his wife, Rosa. Karl, his son by his first wife, Auguste, was not quite eight, and Rosa's own boy, Hermann, was three. Karl grew up")
rep('src/old/page.html',"<li><h3>Who was Karl's mother?</h3><p>The tree has Friedrich Undeutsch marrying Pauline Auguste Schenke in July 1874, thirteen months before Karl was born. But by 1879 Friedrich had a son, Hermann, with Rosina, and she was his wife when he died in 1883. The Teltow marriage book for 1852 to 1876 and burial books for 1841 to 1879 are on Archion. They could show whether Pauline married Friedrich there, and whether she died young.</p></li>",
 "<li><h3>What became of Karl's mother?</h3><p>The Teltow baptism book of 1875 names her: Auguste, born Schenke. By December 1879 Karl's father had a son, Hermann, with a second wife, Rosalie. So Auguste very likely died between those years, but we haven't found her death or her wedding. The Teltow burial books for 1841 to 1879 are on Archion, and the tree puts the wedding on July 5, 1874.</p></li>")
print('keys',K)
