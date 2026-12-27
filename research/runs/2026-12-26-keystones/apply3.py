"Pausa court books, 1651 to 1678. Run once, December 26, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
K=iter(free_keys(4));G=F['GR'];E=F['E'];rows={str(p[0]):p for p in F['P']}
A='https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=572a560f-5e28-41ca-9341-48bbc7af7cf9#digitalisat';PB='Saxon State Archive, Dresden, 12613 Gerichtsbücher, GB AG Pausa Nr. '
NO="The archive doesn't allow its pages to be shown without permission. The link opens one of the books."
a,b=next(K),next(K)
card(a,'Pausa town books nos. 004 and 005: Gall Undeutsch\'s children and widow, 1653 and 1658',PB+'004 and 005','1653 to 1658',A,['On August 31, 1653 Simon Undeutsch bought out a nephew\'s share of a small field. He is called the son of Gallus Undeutsch. The ink is badly blotted, but two readers saw "sein Sohn Simon."','In 1658 Anna Undeutsch, a widow, came to court with her son Gallus. He had borrowed 50 gulden from her to build a house, and had paid back half.','Wolfgang Hase stood beside her as her guardian in court.',NO],['3072','6144','6145','6156'])
card(b,'Pausa town book no. 004: Wolfgang Hase\'s meadows, 1651',PB+'004, folio 32','April 13, 1651',A,['Wolfgang Hase bought two small meadows. They lay beside meadows of his own that had come from "his late father-in-law."','The father-in-law isn\'t named.','In 1652 the heirs of Simon Nagler also had land in the same place, by one reading.',NO],['6156','6157','12314'])
def src(i,*ks):
    if not E.get(i):E[i]=[2,'']
    for k in ks:
        if k not in E[i][1]:E[i][1]+=k
src('6144',a);src('6145',a);src('3072',a);src('6157',b);src('12314',b);src('6156',a,b)
G['6144']=[4,'The 1643 court book lists "the son Simon" among the children of the late Gall Undeutsch. In 1653 the Pausa book has Gallus Undeutsch and "his son Simon." The second page is blotted, but the first is clear.','']
G['3072'][1]="Caspar's deed says he bought the mill from his brother Simon, and that their father had owned it before. It doesn't give the father's first name. Tax records name a Simon as owner in 1681 and 1683, and he was very likely Gall's son. The only other Undeutsch miller there, a Caspar, had died by 1678 and had no son Simon."
G['3072'][2]="Caspar's baptism at Pausa, March 8, 1662, naming both parents."
rows['3072'][4]=rows['3072'][4].replace("He was probably the boy Simon, son of the late Gall, who still had a guardian in 1643.","As a boy he had a guardian, after his father, Gall, died in the war. In 1653 he bought out his nephew's share of a small family field.")
assert "bought out his nephew's share" in rows['3072'][4]
G['6145'][1]="Anna Hase was married to Gall from about 1612, and his widow in 1643 was called Anna. In 1658 a younger Gallus calls the widow Anna his mother. Simon still had a guardian in 1643, so he was born well after the wedding. No page we've read twice calls her Simon's mother."
G['12314']=[2,"The online tree says Rebecca was a Nagler. In 1651 her husband had meadows from his late father-in-law, who isn't named. Simon Nagler's heirs had land in the same place. It fits, but it isn't proof.","Rebecca's burial, about 1673 to 1678, or her marriage, about 1640, in the Pausa church books."]
rows['6157'][4]=rows['6157'][4].replace("We looked for that in the court books and haven't found it.","The court books don't say so, but her husband had meadows from his late father-in-law, and the Naglers had land beside them.")
save()
