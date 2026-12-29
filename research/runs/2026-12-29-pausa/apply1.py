# Run once, December 29, 2026.
import sys;sys.path.insert(0,'scripts')
from records import *
from records import _j
B='https://archive.org/details/beitragekirchengeschichte151619011902/page/'
p,w=_j('data/parishes.json')
for x in p:
    if x['id']=='pausa':
        assert len(x['books'])==1
        x['books']=[dict(name='Baptisms, marriages and burials, each from 1586, by a list printed around 1901. Not among the parishes the Saxon church archive had filmed by January 2026',where='Ask the parish',url=B+'n172',read='no')]
    if x['id']=='thierbach':
        assert len(x['books'])==1
        x['books']=[dict(name='Baptisms, marriages and burials, each from 1579, with no marriages for 1602 to 1605, by a list printed around 1901. Not among the parishes the Saxon church archive had filmed by January 2026: the Thierbach on its list is another village, near Leipzig',where='Ask the parish',url=B+'n199',read='no')]
w(p)
G=F['GR']
def settle(i,old,new):
    assert G[i][2]==old,(i,G[i][2]);G[i][2]=new
settle('6153',"Johann Zisch's baptism at Pausa, about 1640 to 1650. The church books aren't on Archion.","Johann Zisch's baptism at Pausa, about 1640 to 1650. The church books began in 1586. They aren't on Archion, so we'd have to ask the parish.")
settle('12289',"A page that names the younger Gall's mother, or his baptism at Thierbach, about 1584.","A page that names the younger Gall's mother, or his baptism, about 1584. Thierbach's church books began in 1579, so it could be there. We'd have to ask the parish.")
settle('12291',"A record that names Anna's mother.","A record that names Anna's mother. Her baptism, about 1592, could be in Pausa's church books, which began in 1586.")
settle('24576','A court book that names the father of Gall and Jacob. The Mühltroff books have a gap from 1579 to 1595.',"A court book that names the father of Gall and Jacob. The Mühltroff books have a gap from 1579 to 1595. Jobst's burial in 1583 could help too, if the entry names his sons. Thierbach's church books began in 1579.")
save()
edit('ancestry-research-instructions.md',
("**Pausa isn't on Archion,** by Tim's search, so the marriage of Lorenz Hase and Maria Düntzsch, before 1618 (12306, 12307), means asking the parish or the church archive.",
 "**Pausa and Thierbach mean writing to the parish.** Neither is among the parishes the Saxon church archive had filmed by January 2026. See \"From the parish\" under the Undeutsch line."),
("**From the parish or the church archive (Pausa isn't on Archion, by Tim's search; Thierbach not checked):** Thierbach and Pausa church books, burials 1583, and the marriages of Gallus Undeutsch with Anna Hase, and of Michael Hase with Catharina Hadlich.",
 """**From the parish, by letter (December 29, 2026). Best next step on this line.** A list printed around 1901 gives the first year of every church book in Saxony: Thierbach 1579 (no marriages 1602 to 1605), Pausa 1586, Mühltroff 1577 (marriages 1576). They aren't among the parishes filmed by January 2026. The "Thierbach, Leipziger Land" on that list, and the Thierbach near Naumburg on Archion, are other villages. The list shows what existed around 1901, not what survives. A draft letter in German is in `research/runs/2026-12-29-pausa/letter.md`. What to ask for, best first:
1. Thierbach: burial of Jobst Undeutsch, miller at Wallengrün, 1583 (24576). A local historian read this one, so the page probably survives.
2. Thierbach: baptism of Gall Undeutsch, about 1584, with his mother's name (12289).
3. Thierbach: marriage of Gall Undeutsch the elder, about 1579 to 1584, perhaps to Catharina Kemnitz.
4. Pausa: baptism of Anna Hase, about 1592, for her mother (12291). Her parents' marriage may be too early for the book.
5. Pausa: baptism of Caspar Undeutsch, March 8, 1662, for his mother and Simon (3072, 3073).
6. Pausa: marriage of Lorenz Hase and Maria Düntzsch, before January 1618 (12306, 12307).
7. Pausa: baptism of Johann Zisch, about 1640 to 1650 (3076, 6153)."""))
edit('research/queue.md',("- [ ] **Q46. Gottfried or Friedrich Kleinert (46)?**","- [ ] **Q47. The church books of Thierbach (from 1579) and Pausa (from 1586).** Waits for Tim to send the letter in `runs/2026-12-29-pausa/letter.md`. Seven entries, for 24576, 12289, 12291, 3073, 12306, 12307 and 6153.\n- [ ] **Q46. Gottfried or Friedrich Kleinert (46)?**"))
