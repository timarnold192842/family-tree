"Deeper lines, second batch, December 26, 2026. Run once, after apply1."
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-26-deeper-lines/';T=D+'south2/';K=iter(free_keys(20));G=F['GR'];E=F['E']
rows={str(p[0]):p for s in('P','KP') for p in F[s]}
def note(i,*pairs,add=''):
    p=rows[i]
    for a,b in pairs:
        assert p[4].count(a)==1,(i,a,p[4]);p[4]=p[4].replace(a,b)
    if add:p[4]=(p[4].rstrip()+' '+add).strip()
def src(i,*keys):
    e=E.setdefault(i,[2,''])or E[i]
    if E[i] is None:E[i]=[2,'']
    for k in keys:
        if k not in E[i][1]:E[i][1]+=k
key=lambda n:next(k for k,v in F['Q'].items() if n in v[0])
NARA='U.S. census. Public record. Film of the National Archives, on the Internet Archive.'
a,b,c=next(K),next(K),next(K)
record(a,'1870-06-30-census-slaton-dekalb-county','1870-06-30','John Slaton at 12, in Alabama','Census','B. F. Slaton, 60, had a farm at Valley Head, Alabama. In the house were Jane, 48, John, 12, and Mary J., 8. He was born in Georgia and she in Tennessee, the same as Benjamin and Jane, who lived next door to John ten years later.',['k54','k108','k109'],'Valley Head, DeKalb County, Alabama','1870 U.S. census, DeKalb County, Alabama, township 5 range 9, dwelling 38','https://archive.org/details/populationschedu0015unit',
 parts=[(T+'1870-dekalb-al-census-slaton-crop.jpg',.06,.2,1,1)],regions=[('B. F., Jane, John and Mary J.','Ages 60, 48, 12 and 8.',0,.08,.23,.74,.78)],unsure="The 1870 census doesn't say how the people in a house were related. Jane is 48 here and 67 in 1880, so one of the ages is wrong.",width=2200,licence=NARA,publisher='Internet Archive')
record(b,'1880-06-census-powell-walker-county','1880-06','Pete and Florida Powell before Edward was born','Census','In June 1880 a Powell, 41, was farming in Walker County, Georgia, with his wife Florida, 31, a daughter Nancy, 13, and a son of 2 whose name looks like Crick. In 1900 Pete and Florida had a son Cricket, born in March 1878. So this is very likely the same couple.',['k52'],'Walker County, Georgia','1880 U.S. census, Walker County, Georgia, enumeration district 183, page 35, dwelling 316','https://archive.org/details/10thcensus0169unit',
 parts=[(T+'1880-walker-ga-census-sevier-powell-crop.jpg',.05,.1,.95,.62)],regions=[('The Powell house','Florida, Nancy and the little boy.',0,.06,.17,.92,.49)],unsure="We can't read the father's first name. One reader saw Sever and another Levis.",width=2400,licence=NARA,publisher='Internet Archive')
record(c,'1910-04-29-census-powell-slaton-dade-county','1910-04-29','Two families side by side: Powell and Slaton','Census','Edward and Callie Powell had been married a year and had a baby, Maude. His mother was living with them: May, 57, a widow. She had had nine children, and seven were living. Next door were John C. and Laura Slaton, Callie\'s parents, married 31 years with all eight children living.',['k26','k27','k53','k54','k55'],'Dade County, Georgia','1910 U.S. census, Dade County, Georgia, enumeration district 54, sheet 13A, dwellings 218 and 219','https://archive.org/details/13thcensus1910po181unit',
 parts=[(T+'1910-dade-ga-census-ed-powell-may-slaton-crop.jpg',.05,.1,.95,.95)],regions=[('John and Laura Slaton','Dwelling 218. The name is spelled Slatin.',0,.03,.13,.93,.42),('Edward, Callie, Maude and May','Dwelling 219. May is his mother.',0,.03,.52,.93,.93)],unsure='Edward is put down as 23, but he was 17 in 1900 and 37 in 1920.',width=2400,licence=NARA,publisher='Internet Archive')
p1=key('1900 U.S. census, Dade County, Georgia, militia district 1129')
rows['k52'][4]="Edward's father. He was born in Georgia in September 1838. In 1900 he owned a farm in Dade County, Georgia, with no debt on it, and had seven children at home. His wife was Florida. They were together in 1880 too, and probably in 1870. But by 1900 she had borne only two children, who were very likely Nancy and Cricket. The younger six, Edward among them, were probably Mary's. Our guess is that Pete and Florida parted for some years and then married again."
src('k52',b)
for r in R:
    if r['file']=='1900-census-powell-dade-county.jpg':
        r['text']="Pete S. Powell, born in September 1838, owned his farm in Dade County, Georgia, with no debt on it. His son Edward, 17, worked on it as a farm laborer. Bertha, 6, is the sister who was living with Edward in 1920. Pete's wife, Florida, had borne only two children, though seven were at home. So she probably wasn't Edward's mother."
        r['unsure']="The clerk wrote that Pete and Florida had been married 35 years, then changed it to 5. They were already together in 1880. They may have parted and married again, but that's a guess. In 1910 and 1920 Edward's mother is May or Mary, a widow."
note('k53',("Her husband was probably Pete Powell. By 1900 Pete had been married for five years to someone else, Florida, so how Mary came to be called a widow is a puzzle. We don't have her maiden name.","In 1910 she was with Edward too, written down as May, 57, a widow with nine children born and seven living. Edward's father was probably Pete Powell, but in 1900 Pete was living with another wife, Florida. We don't know if he and Mary ever married. We don't have her maiden name."))
G['k53']=[3,"The 1910 and 1920 censuses both list her as Edward Powell's mother, as May and as Mary. Both come from the same household, so they may count as one witness.","Edward's 1941 death certificate, naming his parents."]
for i in('k26','k27','k53','k55','k54'):src(i,c)
rows['k108'][2]='Benjamin F. Slaton';rows['k108'][4]="Very probably John's father. He was born in Georgia, and so were both his parents. In 1870 he had a farm at Valley Head, Alabama, worth $400, with Jane, John, 12, and Mary J., 8. By 1880, at 71, he was farming in Dade County, Georgia, right next door to John and Laura. That census spelled the name Slayton."
rows['k109'][2]='Jane Slaton';rows['k109'][3]='born about 1813 to 1822';rows['k109'][4]="Probably John's mother. She was born in Tennessee. In 1870 she was with Benjamin and John, 12, at Valley Head, Alabama, and in 1880 she and Benjamin lived next door to John. Slaton was her married name."
G['k108']=[3,"In 1870 John, 12, was in Benjamin's house in Alabama. In 1880 the two lived next door to each other in Georgia. The ages and birthplaces fit, but neither census says they were father and son.","A death certificate for John Slaton, naming his parents."]
G['k109']=[3,"In 1870 Jane was in the house with Benjamin and John, 12. Her birthplace, Tennessee, matches what John said in 1880. But in 1900, 1910 and 1920 it says his mother was born in Alabama, so Jane could be a second wife.","A death certificate for John Slaton, naming his parents."]
for i in('k54','k108','k109'):src(i,a)
note('k54',("In 1880 he and Laura had a baby and lived next door to Benjamin and Jane Slayton, who were probably his parents.","In 1870, at 12, he was with Benjamin and Jane Slaton in DeKalb County, Alabama. They were very probably his parents. In 1880 he and Laura had a baby and lived next door to them in Georgia."))
# --- Undeutsch
A='https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=';PB='Saxon State Archive, Dresden, 12613 Gerichtsbücher, GB AG Pausa Nr. '
x,y,z=next(K),next(K),next(K)
card(x,'Pausa town book no. 015: Simon Undeutsch and his children, 1762, and the mill land, 1763',PB+'015','August 6, 1762',A+'0139f9bd-c163-4055-a2ca-da6dfc98471e#digitalisat',['Simon Undeutsch, miller at Unterreichenau, came to court as guardian and father of his children. His wife had died not long before.','The children: Christiana Dorothea, who had married a Roth; Carl Heinrich; Simon; Juliana Sophia; and Anna Magdalena.','They inherited their mother\'s town land.','In 1763 Carl Heinrich, citizen and cabinetmaker, bought the land of the Oberreichenau mill from Johann Gottlob Pickert, "his future brother-in-law."','The archive doesn\'t allow its pages to be shown without permission. The link opens the book.'],['384','768'])
card(y,'Pausa town book no. 003: accounts of Anna Hase\'s guardian, 1612 and 1613',PB+'003','February 1613',A+'5afc8ef9-61ad-443e-80ea-872c8f5c9362#digitalisat',['Paul Erhart was guardian of Anna, "the daughter Michael Hase left behind."','He gave his accounts in front of Anna, her lawful husband, the miller Gall Undeutsch, and her stepfather.','In 1612 he had paid ten schock to "her bridegroom" for the wedding. Her stepfather gave seven.','The archive doesn\'t allow its pages to be shown without permission.'],['6144','6145','12290'])
card(z,'Pausa town book no. 001: the brothers Gall and Jacob Undeutsch, 1593',PB+'001','March 1593',A+'7e558242-b956-4e45-96f5-e41dc4649065#digitalisat',['The brothers Gall and Jacob Undeutsch had owned the mill at Wallengrün together.','Gall gave Jacob his house and farm in Pausa, the Spitzenburg, with land and money, for Jacob\'s half of the mill.','Their father isn\'t named.','The archive doesn\'t allow its pages to be shown without permission.'],['12288','24576'])
G['768']=[4,"In August 1762 Simon came to the Pausa court for his children and listed them. The second is Carl Heinrich. The next year Carl Heinrich, a cabinetmaker, bought the land of the Oberreichenau mill, which was our man's trade and mill.",''];src('768',x);src('384',x)
note('384',add='In 1763 he bought the mill at Oberreichenau from the brother of the woman he was about to marry.')
note('768',add="By 1762 he was a widower with five children.")
G['12290']=[4,'A guardian\'s account of 1613 calls Anna "the daughter Michael Hase left behind" and names Gall Undeutsch as her husband.',''];src('12290',y);note('12290',add='He had died by the time Anna was a girl, and his widow had married again.')
G['6145']=[3,"Anna Hase was married to Gall from about 1612, and his widow in 1643 was called Anna. Simon still had a guardian then, so he was born well after the wedding. No page calls her his mother.","A record that names Simon's mother."];E['6145'][1]+=y
rows['6145'][4]="Daughter of Michael Hase of Pausa. She lost her father young and grew up with a guardian. In 1612 he paid ten schock toward her wedding to Gall Undeutsch, the miller at Unterreichenau. In 1643 she was a widow, and went to court with her son Hans to settle Gall's debts."
src('6144',y);note('6144',add='He married Anna Hase about 1612.')
G['24576'][1]="Jobst had the mill at Wallengrün and died in 1583. The tax register of that year has the brothers Gallus and Jacob Undeutsch as its owners, and a court book of 1593 says the brothers had owned it together. That is what you'd expect if they were his sons, but nothing we have read says so."
G['24576'][2]="A court book that names the father of Gall and Jacob. The Mühltroff books have a gap from 1579 to 1595."
src('12288',z);src('24576',z);note('12288',("In 1583 he owned the mill with his brother Jacob.","In 1583 he owned the mill with his brother Jacob. Ten years later he gave Jacob a house and farm in Pausa for his half."))
for s in S:
    if "eldest son buys" in s['name']:s['facts']=['Carl Friedrich Undeutsch bought the mill at Oberreichenau.','He is called the eldest son of Master Simon Undeutsch, miller at Unterreichenau.','But Simon\'s own list of his children, made the year before, has a Carl Heinrich and no Carl Friedrich. Days later the mill\'s land was sold to Carl Heinrich.','So the clerk may have written the wrong name here. A local historian thinks they were two brothers.']
save()
edit('src/book.md',("Our line runs through Gall.\n","Our line runs through Gall.\n\nHe had married [[6145|Anna Hase]] about 1612. Her father, [[12290|Michael]], had died when she was young, and a guardian looked after her money. His accounts are still there. He paid ten schock to \"her bridegroom, Gall Undeutsch,\" for the wedding, and her stepfather gave seven.[^anna13]\n"),
("[^gall43]: ","[^anna13]: [Pausa town book no. 003](https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=5afc8ef9-61ad-443e-80ea-872c8f5c9362#digitalisat), folios 19 to 23 (in German), Saxon State Archive.\n[^gall43]: "),
("[[k108|Benjamin Slayton]], 71, who was probably John's father.","[[k108|Benjamin Slaton]], 71, who was very probably John's father."))
