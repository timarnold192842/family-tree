"The Trabue and Dupuy wills of 1775. Run once, December 26, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
H='research/runs/2026-12-26-proven-links/huguenots/';k1,k2=free_keys()[:2]
kind=next(r['kind'] for r in R if r['file']=='1852-05-10-will-henry-yarborough.jpg')
PD='Public domain. Page images from the Internet Archive.'
T=H+'1775-will-john-james-trabue-harper1916-p%d.jpg';J=H+'1775-will-john-james-dupuy-dupuy1908-p%d.jpg'
record(k1,'1775-10-10-will-john-james-trabue','1775-10-10',"John James Trabue's will",kind,
 "John James Trabue made his will on October 10, 1775, \"being weak of body.\" By December 21 he was dead, and his goods were being listed. He leaves his wife, Olymp, the upper part of the land they lived on. He names fourteen children, and Elizabeth is one of the four youngest. He also passes on 30 pounds left to his daughter Susannah by her grandfather, John James Duprey. The same gift is in the Dupuy will from that February, so the two wills back each other up. He held people in slavery and shared them out among his wife and children along with the horses and feather beds. The will counts them but gives none of their names.",
 ['h362','h363','h181','h726'],'Chesterfield County, Virginia','Will of John James Trabue, Chesterfield County Will Book 3, page 79, printed in Lillie DuPuy VanCulin Harper, Colonial Men and Times (Philadelphia, 1916), pages 215 to 217',
 'https://archive.org/details/colonialmentimes00harp/page/n508/mode/1up',
 parts=[(T%215,0,.71,1,.9),(T%216,0,.13,1,.92),(T%217,0,.13,1,.55)],
 regions=[('His wife','"My beloved Wife Olymp."',1,.09,.205,.81,.29),('Elizabeth','She shares "the rest of the slaves" with Samuel, Judith and Susannah.',1,.09,.71,.81,.785),('The 30 pounds','Left to Susannah by her grandfather, John James Duprey.',1,.09,.775,.81,.86),('He was dead by December','The inventory was taken on December 21, 1775.',2,.09,.425,.8,.53)],
 unsure="This is a printed extract, and dots show where words were left out. We haven't seen the will book itself.",width=1500,licence=PD,publisher='Internet Archive')
record(k2,'1775-02-09-will-john-james-dupuy','1775-02-09',"John James Dupuy's will",kind,
 "John James Dupuy made his will on February 9, 1775. It was proved on February 27, so he died in between. He gives \"my daughter Olimph Trabue\" 200 acres in Amelia County, a feather bed, and four enslaved people: Stephen, a girl named Temp, a woman named Bettie, and Bettie's daughter Jene. He gives his granddaughter Susanna Trabue 30 pounds. In all he hands more than a dozen people to his children by name.",
 ['h726','h363','h727'],'Cumberland County, Virginia','Will of John James Dupuy, proved in Cumberland County, February 27, 1775, printed in B. H. Dupuy, The Huguenot Bartholomew Dupuy and his Descendants (Louisville, 1908), pages 157 to 162',
 'https://archive.org/details/huguenotbartholo00dupu/page/158/mode/1up',
 parts=[(J%158,0,.76,1,.89),(J%159,0,.11,1,.205),(J%161,0,.24,1,.325),(J%162,0,.11,1,.63)],
 regions=[('His daughter Olympia','200 acres, and Stephen, Temp and Bettie.',0,.06,.765,.95,.885),('Bettie\'s daughter Jene','Given to Olympia too, with "their future increase."',1,.09,.115,.88,.2),('His granddaughter Susanna Trabue','The 30 pounds her father later passed on.',2,.06,.245,.87,.32)],
 unsure="This is printed from a clerk's copy. We haven't seen the will book itself. These are the parts about Olympia and the end. The whole will runs from page 157 to 162.",width=1500,licence=PD,publisher='Internet Archive')
G=F['GR'];E=F['E']
for p in F['HP']:
    if p[0]=='h362':
        p[3]='c.1722–1775';p[4]="The son of the refugee Anthony Trabue, by his own son Daniel's account. The family books say he was born in 1722, but we've found no record of it. He was married to Olympia Dupuy by 1747. They had fifteen children by Daniel's count. He made his will in Chesterfield County on October 10, 1775, and was dead by December 21. He held people in slavery and left them to his wife and children. The 1908 family book says he died on December 23, 1803, and was an ensign in the Revolution. That can't be right: the date belongs to his son James, and the officer was most likely his son John."
    if p[0]=='h363':p[4]=p[4].replace('She married a Trabue,','Her father left her land and four enslaved people in 1775: Stephen, Temp, Bettie and Bettie\'s daughter Jene. She married a Trabue,')
    if p[0]=='h181':p[4]+=" She was a child of seven when her father's will named her in 1775."
C="We've seen it in print, not in the will book."
G['h362']=[3,"His will of 1775 names his daughter Elizabeth. In 1841 her sister Susanna said that Elizabeth married Fenelon Willson. "+C,"The will, Chesterfield County Will Book 3, page 79, and the Willson marriage of April 1794 in Woodford County, Kentucky."]
G['h363']=[3,"Her son Daniel's memoir lists Elizabeth among her children, and her husband's will names Olymp as his wife and Elizabeth as his daughter. We've seen both in print, not the originals.","The Willson marriage of April 1794, Woodford County, Kentucky, or a family Bible."]
G['h726']=[3,"His will of 1775 calls her \"my daughter Olimph Trabue,\" and the parish register of 1729 names him as her father. We've seen both in print, not the originals.","The will book of Cumberland County, February 1775, or the parish register itself."]
G['h727']=[3,"The parish register of 1729 names Olympia's mother as Susane Dupui. We've seen it in print, not the register. Her maiden name, Levilain, comes from a granddaughter's account in 1841 and her father's will.","The parish register itself."]
G['h1452']=[3,"His will of 1743 names \"my son John James Dupuy,\" and his daughter Martha's will of 1740 calls John James her brother. We've seen both in print, not the will books.","The will, Goochland County, proved May 17, 1743."]
G['h724']=[3,"His grandson Daniel wrote in 1827 that John James was the youngest of Anthony's three sons. Daniel was born 36 years after Anthony died and was going by memory.","The will of Magdalene Chastain, Henrico County, made in 1729, which should name her sons."]
for k in('h362','h181','h363'):E[k][1]+=k1
for k in('h726','h363','h727'):E[k][1]+=k2
save()
for r in R:
    if r['file']=='1908-dupuy-book-trabue.jpg':
        for g in r['regions']:
            if g['label']=='Olympia Dupuy':g['note']='Born in King William Parish, Virginia, November 12, 1729; married John James Trabue. The book says he died December 23, 1803. That was his son James. He died in 1775.'
        r['unsure']+=" It gives John James Trabue's death as December 23, 1803, which is wrong. His will and the list of his goods show he died in late 1775."
save()
edit('src/book.md',(" about 1744 and later served as an ensign in the Revolution."," about 1744. His will and her father's, both from 1775, share out enslaved people among the children. Her father's gives names. Olympia got Stephen, Temp, Bettie and Bettie's daughter Jene.[^tw75]"),
 ("[^hwdb]: ","[^tw75]: [Will of John James Trabue](https://archive.org/details/colonialmentimes00harp/page/n508/mode/1up), October 10, 1775, printed in Harper, *Colonial Men and Times* (1916), pages 215 to 217, and [will of John James Dupuy](https://archive.org/details/huguenotbartholo00dupu/page/158/mode/1up), February 9, 1775, printed in Dupuy (1908), pages 157 to 162.\n[^hwdb]: "))
