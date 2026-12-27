"Elisha Slayton as Benjamin's possible father, and Lewis R. Powell in 1830. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-27-open-ends/slaton/';a,b,c=free_keys(3)
L=dict(licence='U.S. census. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, scanned by the Internet Archive')
record(a,'1830-census-elisha-slayton-jackson','1830','Elisha Slayton\'s household','Census',
"In 1830 the census named only the head of each house and counted everyone else by age. Elisha Slayton, in Jackson County, Alabama, had a big family: a man and a woman who were probably he and his wife, nine other boys and young men, and two girls. The ages fit Benjamin, about 21, his mother, Susan, and the Slatons who lived near them later.",
['k216','k217','k108'],'Jackson County, Alabama','1830 U.S. census, Jackson County, Alabama. Internet Archive','https://archive.org/details/populationsc18300001unit/page/n165',[(D+'1830-jackson-al-census-elisha-slayton-crop.jpg',0,0,1,1)],
[('Elisha Slayton','Ages are counted in the columns to the right.',0,.045,.78,.99,.875)],unsure="Nobody but Elisha is named, so this can't show that Benjamin was his son.",original='Elisha Slayton: males, 2 under 5, 2 of 5 to 10, 2 of 10 to 15, 2 of 15 to 20, 1 of 20 to 30, 1 of 40 to 50. Females, 2 of 5 to 10, 1 of 30 to 40',width=1900,**L)
record(b,'1840-census-slayton-dekalb','1840','Four Slayton homes in a row','Census',
"By 1840 four Slayton households stood together on the DeKalb County list: E., F., W. M. and a J. or I. Slayton. F. is probably Benjamin F. He was between 30 and 40, and a woman between 40 and 50 was in his house. She was probably Susan. In 1860 William, Elisha, Stephen, Samuel and George Slaton lived near Benjamin, and the first four said they were born in Georgia, as he did.",
['k108','k217','k216'],'DeKalb County, Alabama','1840 U.S. census, DeKalb County, Alabama, page 5. Internet Archive','https://archive.org/details/populationsc18400004unit/page/n13',[(D+'1840-dekalb-al-slayton-households-crop.jpg',0,0,1,1)],
[('The Slaytons','E., F., W. M. and J. or I. Slayton, one after another.',0,.04,.725,.8,.965)],unsure="The census doesn't say how the four were related. The older Elisha isn't there. He had probably died or moved.",original='E. Slayton\nF. Slayton\nW. M. Slayton\nJ. [or I.] Slayton',width=2200,**L)
record(c,'1830-census-lewis-powell-hall','1830','Lewis R. Powell in Hall County','Census',
"Lewis R. Powell was in Hall County, Georgia, in 1830, with a wife, four small boys and a girl. He was there in 1820 too. He's probably the Lewis R. Powell who was in Walker County by 1850 with a boy called Severe in the house. Pete Powell wasn't born until 1838.",
['k104'],'Hall County, Georgia','1830 U.S. census, Hall County, Georgia, sheet 72, line 3. Internet Archive','https://archive.org/details/populationsc18300018unit/page/n143',[(D+'1830-hall-ga-lewis-r-powell-crop.jpg',0,0,1,1)],
[('Lewis R. Powell','He was put down as 20 to 30.',0,.09,.63,.99,.745)],unsure="His ages don't agree. This page makes him born after 1800, and the 1850 census about 1792.",original='Lewis R Powell: males, 3 under 5, 1 of 5 to 10, 1 of 20 to 30. Females, 1 of 10 to 15, 1 of 20 to 30',width=2200,**L)
person('k216','Slaton','Elisha Slayton','living 1830',"Possibly Benjamin's father. In 1830 he was between 40 and 50, the head of a household of thirteen in Jackson County, Alabama. Ten years later four Slayton homes stood side by side in DeKalb County, the next county, and the older woman with F. Slayton was probably his widow, Susan. The name was spelled both Slaton and Slayton.",2,a+b,2,"His household of 1830 fits by age: Benjamin would have been about 21, and five other Slatons who lived near Benjamin in 1860 fit as his brothers. One of them was called Elisha, and so was one of Benjamin's sons. But no page names Benjamin's father.","An estate paper for Elisha or Susan Slaton, DeKalb or Jackson County, Alabama, 1830 to 1845.",born=F['TR'].get('k108',{}).get('b','United States'))
def note(i,x,y):
    r=next(r for r in F['KP'] if r[0]==i);assert x in r[4],(i,x);r[4]=r[4].replace(x,y)
note('k217',"Her husband may have been Elisha Slayton, who was in Jackson County, Alabama, in 1830 with a household that fits by age. That's only a lead.","Her husband may have been Elisha Slayton.")
note('k104',"He was a farmer in Walker County, Georgia.","He was in Hall County, Georgia, in 1820 and 1830, with a wife and young children, and later a farmer in Walker County.")
r=next(r for r in F['KP'] if r[0]=='k104');r[3]='born about 1792 to 1804';r[4]+=" A Newton Powell, who lived two doors from Pete in 1870, may have been another son. If Newton's death certificate names his father, that would help."
F['E']['k104'][1]+=c;F['E']['k217'][1]+=a+b;F['E']['k108'][1]+=b
save()
