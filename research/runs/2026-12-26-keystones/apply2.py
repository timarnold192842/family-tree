"Slaton and Lee censuses. Run once, after the merge of December 26, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-26-keystones/south/';K=iter(free_keys(6));G=F['GR'];E=F['E']
L_='U.S. census. Public record. Film of the National Archives, on the Internet Archive.'
a,b,c=next(K),next(K),next(K)
record(a,'1850-12-13-census-slaton-dekalb','1850-12-13','Benjamin and Jane Slaton, just married','Census',"Benjamin F. Slaton, 40, and Jane, 30, are both marked as married within the year. Susan Slaton, about 61, was living with them. She was born in Georgia, like Benjamin, and couldn't read.",['k108','k109','k217'],'DeKalb County, Alabama','1850 U.S. census, DeKalb County, Alabama, dwelling 462','https://archive.org/details/7thcensus0005unit',
 parts=[(D+'1850-dekalb-al-census-slaton-crop.jpg',.08,.05,.98,1)],regions=[('Benjamin, Jane and Susan','The marks at the right of the first two lines mean married within the year.',0,.08,.75,.97,.95)],unsure="The page doesn't say how Susan was related to Benjamin.",width=2100,licence=L_,publisher='Internet Archive')
record(b,'1860-08-03-census-slaton-dekalb','1860-08-03','John Slaton at two','Census',"Ten years on, Benjamin and Jane had four children at home in Valley Head, Alabama. John was the youngest, at 2. Susan, 68, was still with them. Benjamin put his land at $1,000 and everything else he owned at $6,000.",['k54','k108','k109','k217'],'Valley Head, DeKalb County, Alabama','1860 U.S. census, DeKalb County, Alabama, Valley Head, dwelling 130','https://archive.org/details/populationschedu009unit',
 parts=[(D+'1860-dekalb-al-census-slayton-crop.jpg',.03,.3,.9,1)],regions=[('The Slaton house','Benjamin, Jane, Susan and four children.',0,.05,.32,.9,.93)],unsure="$6,000 is a lot beside a farm worth $1,000. It may mean that he enslaved people, who were counted on another list. We haven't read that list. His age could be 51 or 57.",width=2100,licence=L_,publisher='Internet Archive')
record(c,'1940-census-homer-lee-dade','1940','Homer Lee, a widower with three girls','Census','In 1940 Homer Lee was a widower, renting a farm in Dade County with his daughters Audrie, 16, Cathaline, 14, and Inez, 12. Mary Lou had died in December 1936.',['k24','k25'],'Dade County, Georgia','1940 U.S. census, Dade County, Georgia, militia district 1129, enumeration district 41-9, household 12','https://nara-1940-census.s3.us-east-2.amazonaws.com/population-schedules/ga/dade-county/ed/41-9/m-t0627-00662-00826.jpg',
 parts=[(D+'1940-dade-ga-census-homer-lee-crop.jpg',0,.05,1,.96)],regions=[('Homer Lee and his daughters','Wd means widowed.',0,.02,.72,.99,.93)],width=2000,licence='U.S. census. Public record. Image from the National Archives.',publisher='National Archives')
person('k217','Slaton','Susan Slaton','born about 1790','Probably Benjamin\'s mother. She was born in Georgia. She was living in his house in DeKalb County, Alabama, in 1850 and still there in 1860, at 68. The census says she couldn\'t read or write. Slaton was her married name.',2,a+b,3,"She was in Benjamin's house in 1850 and 1860, about twenty years older than he was, with the same name and birthplace. Neither census says how they were related. She could be an aunt or a stepmother.","Benjamin's marriage record of about 1850, or an estate paper that names his mother.",born='United States')
rows={str(p[0]):p for p in F['KP']}
def note(i,*pairs,add=''):
    p=rows[i]
    for x,y in pairs:
        assert p[4].count(x)==1,(i,x,p[4]);p[4]=p[4].replace(x,y)
    if add:p[4]=(p[4].rstrip()+' '+add).strip()
def src(i,*ks):
    for k in ks:
        if k not in E[i][1]:E[i][1]+=k
for i in('k108','k109'):src(i,a,b)
src('k54',b);src('k24',c);src('k25',c)
G['k108'][1]="John was in Benjamin's house in Alabama in 1860, at 2, and in 1870, at 12. In 1880 the two lived next door to each other in Georgia. The ages and birthplaces fit, but no census says they were father and son."
G['k109'][1]="Jane had married Benjamin by 1850, eight years before John was born, and John was with them in 1860 and 1870. In 1880 John said his mother was born in Tennessee, as Jane was. In 1900, 1910 and 1920 it says Alabama."
note('k108',add='He and Jane had married about 1850.');note('k109',add='She had married Benjamin by December 1850.')
G['k25'][1]="Robert was in the house with Homer and Mary Lou in 1920 and 1930, and was born ten months after they married. His 1967 death certificate gives his mother as Mary Farr. But Homer was still a widower in 1940, and we found no Farr who fits. The son who gave the name was born after Mary Lou died."
save()
