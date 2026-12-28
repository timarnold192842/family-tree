"Fixes from the third claim check (claims-3.md). Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
rec={r['file'][:-4]:r for r in R};src={s['key']:s for s in S}
def rep(f,a,b,q='text'):
    r=rec[f];assert r[q].count(a)==1,(f,a[:60],r[q].count(a));r[q]=r[q].replace(a,b)
def note(i,a,b):
    for r in F['P']+F['KP']:
        if str(r[0])==i:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b);return
    raise SystemExit(i)
def fact(name,a,b):
    s=[s for s in S if s['name'].startswith(name)];assert len(s)==1,name
    n=[i for i,f in enumerate(s[0]['facts']) if a in f];assert len(n)==1,(name,a)
    s[0]['facts'][n[0]]=s[0]['facts'][n[0]].replace(a,b);return s[0]
note('12288','who was at Borna by 1567 or 1568, became town judge there and left Jacob 700 gulden.',"who became town judge of Borna and left Jacob 700 gulden. Christoph's name is in a Borna town book by 1567 or 1568, and by 1574 he had a house there.")
b=fact('Borna town books nos. 097 and 099',"That same spring the two men bought land that had been the late Wolf Schrey's, whom the page calls their dear father. They had very probably married his daughters.","That same spring the two men and Miss Agnes Schrey bought land that had been the late Wolf Schrey's, called \"their dear late father.\" The page doesn't say whose father he was.")
b['facts'].insert(1,"By 1574 he had a house in the Pegau street.");b['facts'].insert(-1,"In 1580 Christoph's wife, Anna, had a share in Wolf Schrey's estate. So she was very probably his daughter.")
f='1840-census-abbeville-yarbrough'
rep(f,"Two sons were 15 to 19, which fits John and Henry.","Two young men in the house were 15 to 19, which fits his sons John and Henry.")
rep(f,"in his twenties, with a wife and two small girls.","in his twenties, with a woman the same age and two small girls.")
rep(f,"One small thing doesn't fit: we thought","Some things don't fit. George, about 24, isn't there, and a boy of 10 to 14 and a young woman match nobody we know. We also thought",'unsure')
rep(f,"1 of 15 to 20 [?]; 1 of 50 to 60.\n[Facing","1 of 15 to 20; 1 of 50 to 60.\n[Facing",'original')
note('k204','and a J. M. Yarbrough close by in 1840.','and a J. M. Yarbrough two sheets away in 1840.')
g='1843-official-register-rising-fawn-postmaster'
rep(g,"His pay was $5.56.","The book puts his pay at $5.56 and doesn't say for how long.")
rep(g,"The first sum is his pay and the second is what the post office brought in.","The first sum is his pay. The second is headed \"net proceeds.\"",'unsure')
k=free_keys(1)[0]
card(k,"1820 census, Buncombe County, North Carolina: Benjamin Posey",'National Archives film, on the Internet Archive','1820','https://archive.org/details/populationsc18200080unit/page/n69/mode/1up',
 ["Benjamin Posey is on the line above Elijah Williamson. A local history says Benjamin married Elijah's daughter Rachel.","He had one boy under 10 and two boys of 10 to 15.","Only the heads of houses are named, so nothing says one of the boys was John.","Benjamin held people in slavery. The number on the facing page is written over and hard to read."],['k98'])
F['E']['k98'][1]+=k
note('k98','and John was about nine to eleven.','and John was about ten by most records.')
note('224',"and most of the people poor.","and most of the people poor. He doesn't mention the Fischers.")
note('24614','By 1593 he had bought a house in Pausa,','In 1592 he bought a house in Pausa,')
note('24614',"a Georg Düntzsch of Ebersgrün, probably his brother,","a Georg Düntzsch of Ebersgrün, probably his brother since Fabian had half a farm there,")
note('24628','In 1593 Fabian Düntzsch had the house next door.','In 1592 Fabian Düntzsch bought the house next door.')
s=fact('Pausa town book no. 001: Fabian Düntzsch buys a house',"Fabian Düntzsch bought a house in Pausa for 79 gulden and paid it off by September 1593.","Fabian Düntzsch bought a house in Pausa for 79 gulden early in 1592, and had paid it off by September 1593.")
old=s['name'];s['name']=old.replace('buys a house, 1593','buys a house, 1592');F['Q'][s['key']][0]=s['name'];s['date']='1592'
fact('Pausa town book no. 002: Fabian Düntzsch',"or that Georg and Fabian were brothers.","or that Georg and Fabian were brothers. We think they probably were: they have the same surname and the same share, and Fabian had half a farm at Ebersgrün, where Georg lived.")
save()
edit('src/old/page.html',("We've now looked through most of the Mühltroff and Pausa court books of those years that are online, and no page we've seen names the brothers' father.","We've now searched the Mühltroff and Pausa court books that are online. We read some whole, and in others only the index and the pages it led to. No page we've seen names the brothers' father."))
edit('src/book.md',("Haberland Drive.[^hab]","Haberland Drive.[^haberl]"),("[^hab]: Censuses of Monitor","[^haberl]: Censuses of Monitor"),
 ("A doctor had described that street in 1806, when Franz Wilhelm was a young man there.","He'd been born on that street, and a doctor described it in 1806, when Franz Wilhelm was 21 or 22."))
