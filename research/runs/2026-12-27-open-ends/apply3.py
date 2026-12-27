"Corrections from the second look at the keystone run. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
def sub(path,*pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        n=s.count(a);assert n>=1,(path,a[:60]);s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
sub('data/land.json',
 ('[13.265724, 52.401334]' if '[13.265724, 52.401334]' in open('data/land.json').read() else '[13.265724,52.401334]','[13.2706, 52.402]'),
 ("lived here in 1883, the year he died. The pin marks today's Lindenstrasse. We haven't checked that it's the same street.","lived on this street in 1883, the year he died. It's now called Potsdamer Strasse. We can't tell which house was number 38, so the pin only marks the middle of town."),
 ('Lindenstraße, 14513 Teltow','Potsdamer Straße, 14513 Teltow'),
 ("Ernest Grigg's home from 1929 at the latest until just before he went into a nursing home in 1979, the year he died at 103.","Ernest Grigg's home by 1929. His 1979 obituary says he had lived here before the nursing home. He died that year at 103."),
 ("He was 103, and still played the harmonica and concertina now and then.","He was 103, and still played the harmonica and concertina now and then. The paper doesn't say whether it was East or West Midland Road, so the pin is our best guess."))
l=open('data/land.json',encoding='utf-8').read();i=l.index('"colonial"');j=l.index('"near"',i);k=l.index('0',j);assert k-j<10;open('data/land.json','w',encoding='utf-8').write(l[:k]+'1'+l[k+1:]);json.load(open('data/land.json'))
sub('src/old/page.html',
 ("he had a wife, Margaretha, a daughter of nine and a baby of one and a half, at least one more child, and a father still living.","he had a wife, Margaretha, five children from 11 down to a baby of one and a half, and a father still living."),
 ("The nine-year-old was Maria Anna. Fifteen","One of the older children, Maria Anna, was nine. Fifteen"),
 ("Their grandmother on the Fischer side had died that May.","Their grandmother on the Fischer side had died the May before, in 1883."),
 ("Mary was his aunt or his sister.","Mary was probably his aunt or his sister. The census doesn't say, and she was old enough to be his mother."),
 ("The lawyers also tried to add a charge for the whipping","The government's lawyer also tried to add a charge for the whipping"))
sub('capture/period/period.json',
 ("He played on the unbeaten 1950 team","He played on the 1950 team, unbeaten until its bowl game,"),
 ("bought a mill here around 1614. These buildings are much later.","may have bought a mill in this village around 1614. The mill our line owned later, the Zebaothsmühle, is a different one. These buildings are much later."))
sub('src/book.md',('Norman in the fall of 1950, the unbeaten season, from the college yearbook.','Norman in the fall of 1950, when the team was unbeaten until its bowl game. From the college yearbook.'))
for r in F['P']:
    if r[0]==4:r[4]=r[4].replace("Valparaiso's unbeaten 1950 football team, and baseball too,","Valparaiso's 1950 football team, unbeaten until its bowl game, and baseball too,");assert 'bowl game' in r[4]
    if r[0]==98516:r[4]+=" By September 1587 he was dead, and Caspar was paying a stepmother, Katharina, what he had left her."
    if r[0]==140:r[4]=r[4].replace("by his death certificate.","by his 1921 death certificate. The undertaker gave the details, for a man who died in the county home.")
    if r[0]==3072:r[4]=r[4].replace("As a boy he had a guardian","He was very likely the Simon who as a boy had a guardian");assert 'very likely the Simon' in r[4]
w="The online tree gives this link, but it's probably wrong. A Matilda Pomerening was 17 in 1880, in Ecorse. Ours would have been 12, and she told three censuses she came in 1887 or later. An August and Minnie Pomaranky, in Homer in 1900, had come in 1874. They may be the same couple as in Ecorse, but the wife's name and age don't match."
for i in('38','39'):F['GR'][i][1]=w
F['GR']['49258'][1]+=" That this daughter was called Anna comes only from the online tree."
n=0
for r in R:
    if r['file']=='1871-12-17-klan-hearing-severe-powell.jpg':
        for a,z in(("McKaig said he gave the order himself, and called Powell","J. P. McKaig, the Klan's leader there, said he gave the order himself. He called Powell"),("and that McKaig, one of the men who whipped him, had","and that the other McKaig, one of the men who whipped him, had")):assert a in r['text'],a;r['text']=r['text'].replace(a,z)
        n+=1
    if r['file']=='1860-census-kolb-as-curbe.jpg':r['unsure']=(r['unsure']+' Rachel is 36 where Kate should be about 41, and she and Thomas are from Baden, not Bavaria.').strip();n+=1
for c in S:
    if c['key']=='7':c['facts'].append('A list of the stones has George and Jane together at Oakland, in plot 9-1.');n+=1
    if c['key']=='a':c['facts'].append("Another copy of the notice says she would be entombed in her church's columbarium after the funeral on October 27, 2011.");n+=1
    if c['key']=='C':c['facts']+=["Burials at St Dennis: Robert Grigg on August 10, 1867, aged 81; Mary Grigg on August 6, 1818, aged 88; and a Robert Grigg in 1755.","Burials nearby: Jonathan Coad on January 5, 1802, and a Francis Bullan on February 8, 1765, both at St Stephen-in-Brannel; a Richard Hawken of Ruthoes on September 6, 1820, aged 84, at St Columb Major."];n+=1
assert n==5,n;save()
