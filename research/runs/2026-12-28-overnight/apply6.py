"The facing census pages. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
O='research/runs/2026-12-28-overnight/overleaf/'
LIC='U.S. census. Public record. Film of the National Archives, on the Internet Archive.'
k=free_keys(4)
full=(0,0,1,1)
def new(key,id,date,title,text,people,place,source,url,img,label,note,box_,original,unsure=''):
    record(key,id,date,title,'Census',text,people,place,source,url,[(img,*full)],[(label,note,0,*box_)],unsure=unsure,original=original,licence=LIC,publisher='National Archives, on the Internet Archive')
new(k[0],'1830-census-habersham-countryman-facing-page','1830','One person who was deaf, at Andrew Countryman\'s',
 "This is the right-hand half of Andrew Countryman's line in 1830. There were five people in the house, and one, aged 14 to 25, was deaf and couldn't speak. The left-hand page has one girl of 15 to 20 there. She was very probably Mary, who was 35 in 1850. Nobody was enslaved in the house.",
 ['k100'],'Habersham County, Georgia','1830 U.S. census, Habersham County, Georgia, the page facing 57. National Archives','https://archive.org/details/populationsc18300018unit/page/n114',O+'1830-habersham-ga-facing-page-andrew-countryman-crop.jpg',
 "Andrew Countryman's line",'Total 5, and a 1 under "deaf and dumb, 14 to 25."',(.70,.80,.96,.87),
 "[Headings:] SLAVES. FREE COLORED PERSONS. TOTAL. WHITE PERSONS included in the foregoing: Who are Deaf and Dumb, under fourteen years of age; of the age of fourteen and under twenty-five; of twenty-five and upwards. Who are Blind. ALIENS, Foreigners not naturalized.\n\nAndrew Countryman's line: Total 5. Deaf and dumb, 14 to 25: 1.",
 "Names are only on the left-hand page. We matched the lines by the totals. A boy of 15 to 20 was in the house too, so the mark could be his.")
new(k[1],'1840-census-cass-andrew-countryman-facing-page','1840','The deaf woman at Andrew Countryman\'s, ten years on',
 "This is the right-hand half of Andrew Countryman's line in 1840. Again there were five people, and one was deaf and couldn't speak, this time 25 or over. That fits the woman in her twenties on the left-hand page, and Mary, who was 35 in 1850. One white person over 20 in the house couldn't read or write. Nobody was enslaved there.",
 ['k100'],'District 822, Cass County, Georgia','1840 U.S. census, District 822, Cass County, Georgia, the page facing 94. National Archives','https://archive.org/details/populationsc18400038unit/page/n191',O+'1840-cass-ga-facing-page-andrew-countryman-crop.jpg',
 "Andrew Countryman's line",'Total 5, and a 1 under "deaf and dumb, 25 and upwards."',(.28,.74,.95,.83),
 "[Headings:] SLAVES. TOTAL. NUMBER OF PERSONS IN EACH FAMILY EMPLOYED IN. PENSIONERS FOR REVOLUTIONARY OR MILITARY SERVICES. DEAF AND DUMB, BLIND AND INSANE WHITE PERSONS. DEAF, DUMB, BLIND AND INSANE COLORED PERSONS. SCHOOLS, &c.\n\nAndrew Countryman's line: Total 5. Agriculture 1. Deaf and dumb, 25 and upwards: 1. Over 20 who cannot read and write: 1.",
 "Names are only on the left-hand page. We matched the lines by the totals. The film is slanted.")
new(k[2],'1830-census-abbeville-yarbrough-facing-page','1830','Three people enslaved by Henry Yarbrough',
 "This is the right-hand half of Henry Yarbrough's line in 1830. It counts three people he enslaved: a boy under 10, a boy or man of 10 to 24, and a girl or woman of 10 to 24. The census didn't write down their names. Twelve people lived there in all. The line above is James Powell's. In his will of 1852, Henry names a James Powell as the husband of his daughter Stacy, who had died.",
 ['k204','k205','k102'],'Abbeville District, South Carolina','1830 U.S. census, Abbeville District, South Carolina, the page facing 28. National Archives','https://archive.org/details/populationsc18300169unit/page/n60',O+'1830-abbeville-sc-facing-page-henry-yarbrough-crop.jpg',
 "Henry Yarbrough's line",'1 male under 10, 1 male of 10 to 24, 1 female of 10 to 24. Total 12.',(.05,.61,.78,.67),
 "[Headings:] SLAVES. MALES. FEMALES. FREE COLORED PERSONS. TOTAL.\n\nHenry Yarbrough's line: Slaves, males: under ten, 1; ten to twenty-four, 1. Females: ten to twenty-four, 1. Total 12.\n\nJames Powell's line, above: no slaves. Total 2.",
 "Names are only on the left-hand page. We matched the lines by the totals.")
rec={r['file']:r for r in R}
def rep(f,a,b,k='text'):
    r=rec[f+'.jpg'];assert r[k].count(a)==1,(f,a);r[k]=r[k].replace(a,b)
rep('1830-census-habersham-countryman','The index says someone in this house aged 14 to 24 was deaf.','The facing page marks one person of 14 to 25 in this house as deaf.')
rep('1830-census-habersham-countryman','The mark for the deaf person is on the facing page, which we haven\'t seen.','The mark for the deaf person is on the facing page, which is a record of its own here.','unsure')
rep('1840-census-cass-andrew-countryman','The woman in her twenties fits Mary,','The facing page marks one person of 25 or over as deaf. The woman in her twenties fits Mary,')
rep('1830-census-abbeville-yarbrough','The index says three people were enslaved here. They\'re counted on the facing page, which we haven\'t seen.','Three people were enslaved here. They\'re counted on the facing page, which is a record of its own here.','unsure')
rep('1840-census-peter-crow-rabun-county',"The page of 1850 ends with Margaret, so we can't say yet whether the second boy was still with them.","The second boy isn't with them there. The house finishes on the next page, with three Carpenters.")
for id,ks in(('k100',k[0]+k[1]),('k204',k[2])):F['E'][id][1]+=ks
for r in F['KP']:
    if r[0]=='k203':
        a="She may be the Nancy Countryman who married Peter Crow in December 1830, when she'd have been about 14 to 16."
        assert a in r[4];r[4]=r[4].replace(a,a+" Andrew Countryman had one girl at home that year, and she was very probably Mary, who was deaf. So if Nancy was Andrew's daughter, she wasn't living with him.")
    if r[0]=='k204':
        a="He enslaved 23 people when he died,";assert a in r[4];r[4]=r[4].replace(a,"The Henry of 1830 enslaved three people. When our Henry died it was 23,").replace('and the inventory of his estate','and the inventory of his estate')
save();print(k)
edit('src/old/page.html',("An index to that census says someone aged 14 to 24 in his house was deaf. By 1840 he had moved more than 70 miles, to Cass County, and a woman in her twenties was with him.","The census that year put a mark on his line for one person, aged 14 to 25, who was deaf and couldn't speak. By 1840 he had moved more than 70 miles, to Cass County. A woman in her twenties was with him, and the mark for one deaf person is there again."),
 ("<small>Censuses of 1830 to 1860. For 1830 we have only an index</small>","<small>Censuses of 1830 to 1860. In 1830 and 1840 only the head of the house is named, so the marks are matched to Mary by age</small>"))
import json
p='data/app.json';raw=open(p,encoding='utf-8').read()
a='"1840-census-cass-andrew-countryman"';i=raw.index('"1850": {') if '"1850": {' in raw else raw.index('"1850":{')
j=raw.index('"1840-census-cass-andrew-countryman"',i)
raw=raw[:j]+'"1830-census-habersham-countryman-facing-page", "1840-census-cass-andrew-countryman-facing-page", '+raw[j:]
json.loads(raw);open(p,'w',encoding='utf-8').write(raw)
