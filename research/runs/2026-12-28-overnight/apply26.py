"Fixes from claims-7. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
def note(i,*prs):
    for side in('P','HP'):
        for r in F[side]:
            if str(r[0])==i:
                for a,b in prs:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b)
                return r
    raise SystemExit(i)
def cd(t):
    x=[s for s in S if s['name'].startswith(t)];assert len(x)==1,(t,len(x));return x[0]
def fact(s,a,b):
    i=[n for n,f in enumerate(s['facts']) if f==a];assert len(i)==1,(s['name'],a);s['facts'][i[0]]=b
C1=cd("Pausa town book no. 003: Caspar Seusel's house");C2=cd("Pausa town book no. 002: Mayor Hans Nagler's house");C3=cd("Pausa town book no. 001: the heirs of Mayor Hans Seusel");C4=cd("Pausa town book no. 001: Gall Undeutsch buys a house, June 14, 1585")
C1['facts'].insert(0,"This is the receipt. The house had been divided earlier; the page doesn't say when.")
C2['publisher']=C2['publisher'].replace('folios 157 and 158','folios 157 to 159')
C2['facts'].insert(3,"The other three left Johann part of their shares for the same reason: Lorenz Nagler 7 gulden, Barthel Frantz 9 and Hans Liebolt 5.")
fact(C3,"The money was split four ways. Caspar Helmert and the two Hases took one share together, so they were probably the children of a daughter who had died.","After the debts, the rest was split four ways, and one share was Caspar's own. Caspar Helmert and the two Hases took one share together, so his wife and the Hases were probably the children of a daughter who had died.")
fact(C4,"Gall Undeutsch bought the Spitzenburg, a house at Pausa, from Georg Nolckel for 302 gulden, in three payments.","Gall Undeutsch bought the Spitzenburg, a house at Pausa with a yard, fields and meadows, from Georg Nolckel for 302 gulden, in three payments.")
fact(C4,"His witnesses were the mayor, and Adam Prager and Jacob Undeutsch, \"both of Wallengrün.\"","His witnesses were Matthes F...ter, who is also called mayor, and Adam Prager and Jacob Undeutsch, \"both of Wallengrün.\" The mayor in office was Hans Nagler, and a Caspar Seuss sat on the council.")
C4['people']+=['49256','49258']
note('12288',("In 1585 he bought a house in Pausa, and Jacob and Adam Prager came in from Wallengrün as his witnesses. Ten years later he gave Jacob a house and farm in Pausa for his half.","In 1585 he bought a house and farm in Pausa, the Spitzenburg, and Jacob and Adam Prager came in from Wallengrün as his witnesses. In 1593 he gave Jacob that house and farm for his half of the mill."))
note('24629',("In November 1614, when he became a pastor, he wrote","In November 1614, when he was ordained, he wrote"),("A month later Lorenz's three children inherited from Caspar Seusel together.","A page from that December has Lorenz's three children among Caspar Seusel's heirs, sharing one part."),("and probably before December 1614.","and probably before December 1614. The family tree gives her dates."))
F['GR']['24629'][1]="In December 1614 Lorenz Nagler's three children, not named, were among Caspar Seusel's heirs. In April 1615, four months later, Lorenz's heirs were exactly three, Johannes, Simon and Rebecca, and they shared what their father and late mother had left. Johannes had named his mother as Anna Seusel. No single page says it all, but together they make her the mother of all three."
note('49256',("His house stood in the town, and it burned to the ground in 1602. He had set its price himself, 150 gulden, while he was alive.","His house stood in the town. He had set its price himself, 150 gulden, while he was alive, and his son Johann took it over. It burned to the ground in 1602, but we don't know if Hans lived to see it. He was very probably the Mayor Hans Nagler in office when Gall Undeutsch bought a house in Pausa in 1585."))
note('24628',("His children divided what he left in April 1615.","He gave his brother Johann 7 gulden toward the losses from a fire. He was alive in December 1614. His children divided what he left in April 1615."))
note('98516',("when his heirs let Caspar have his house","when the other heirs let Caspar have his house"))
g=F['GR']['h1520'];a="In 1760 he calls himself his father's son and heir, so an older brother had probably died.";assert g[1].count(a)==1;g[1]=g[1].replace(a,"The younger Nathaniel called himself his father's son and heir in 1760, so an older brother had probably died.")
E_=F['E']
for i,c in(('24629','ᓅ'),('24628',C1['key']+C2['key']),('12314',C1['key']),('12317',C1['key']),('49256',C4['key']),('49258',C4['key'])):
    for x in c:
        if x not in E_[i][1]:E_[i][1]+=x
rec={r['file'][:-4]:r for r in R};b=rec['1813-benedict-baptists-polhill'];b['people'].append('h1520');assert b['source'].count('pages 183 and 184')==1
b['source']=b['source'].replace('pages 183 and 184','pages 183 and 184, with pages 172 and 185')
b['original']+="\n\n[Page 172, footnote, not shown:] Polhill was the grandfather of the present Thomas Polhill, of Newington, who writes me, that it is doubtful in his mind whether he was a Baptist."
j=[n for n,s in enumerate(S) if s['name'].startswith('James N. Arnold, Vital Record of Rhode Island, volume 6, Warren')];assert len(j)==1;K=S.pop(j[0])['key'];del F['Q'][K]
record(K,'1839-11-03-marriage-warren-luther-barton','1839','Joseph H. Luther marries Catherine Barton','Book',"A Joseph H. Luther married Catherine Barton at Warren, Rhode Island, on November 3, 1839. The 1850 census has a Joseph H. and a Catherine, 33, in one house with John H. Luther, a student of 24. So this was probably John Hill Luther's father, marrying again after his first wife, Nancy, had died.",['h92','h93'],'Warren, Rhode Island','James N. Arnold, Vital Record of Rhode Island, volume 6 (1894), Warren, page 29','https://archive.org/details/vitalrecordofrho0006jame',
 [('research/runs/2026-12-26-proven-links/luther/1894-arnold-warren-marriages-luther.jpg',.19,.07,.84,.44)],[('Joseph H. and Catherine','Married by Rev. John C. Welch.',0,.21,.224,.82,.25)],
 original="[The line for this couple:] 4-24 LUTHER Joseph H., and Catherine Barton; m. by Rev. John C. Welch, Nov. 3, 1839.",unsure="The page doesn't give anybody's age or parents, or say if either had been married before. This is a printed list made from the town's books.",licence='Published 1894. Public domain. Scan from the Internet Archive.',publisher='Internet Archive',width=1700)
save()
edit('src/old/page.html',("<p>Caspar Seusel of Pausa left a house, a widow and too many heirs to live in it. On December 12, 1614 they came before the mayor. Hans Keltz, the husband of Caspar's daughter Margaretha, took the house for 260 gulden. The widow had 170 of that.","<p>Caspar Seusel of Pausa left a house, a widow and three sets of heirs. When they divided it, Hans Keltz, the husband of his daughter Margaretha, took the house for 260 gulden. On December 12, 1614 two of the others came before the mayor and said they'd been paid. The widow had 170 of the 260."),
 ("Johannes had been ordained that November, and he'd written down his parents' names.","Johannes had been ordained in November 1614, a month before the page about the house, and he'd written down his parents' names."),
 ("Lorenz's father, Hans, had been mayor, and his house burned to the ground in 1602 with others in the town. When his debts were paid,","Lorenz's father, Hans, had been mayor, and his son Johann took over his house. It burned to the ground in 1602, with others in the town. The page doesn't say whether Hans was still alive. When his debts were paid,"),
 ("Georg, a pastor, gave his share to his brother Johann, who was taking the house, toward what the fire had cost.","Georg, a pastor, gave his whole share back to Johann toward what the fire had cost. Lorenz left him 7 gulden of his, and the two brothers-in-law 9 and 5."),
 ("the front part of the threshing floor and the space up above it,","the front part of the threshing floor, the storage bay beside it and the space up above,"))
edit('data/story_trees.json',('"w": "Johann Hartmann", "x": "cantor at Auma"','"w": "Johann Hartmann", "x": "he was cantor at Auma"'))
edit('src/book.md',("He ran a girls' school in Kansas City","Luther ran a girls' school in Kansas City"))
