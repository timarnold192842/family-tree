# Run once, December 29, 2026. Fixes after the claim check.
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-29-pausa/';G=F['GR'];Lp='By a list printed around 1901, '
G['6153'][2]="Johann Zisch's baptism at Pausa, about 1640 to 1650. "+Lp+"the church books begin in 1586. They aren't on Archion, so we'd have to ask the parish."
G['12289'][2]="A page that names the younger Gall's mother, or his baptism, about 1584 by the online tree. "+Lp+"Thierbach's church books begin in 1579, so it could be there. We'd have to ask the parish."
G['12291'][2]="A record that names Anna's mother. "+Lp+"Pausa's church books begin in 1586. The online tree dates the marriage January 31, 1592, and Anna's birth that November, so both could be there."
G['24576'][2]="A court book that names the father of Gall and Jacob. The Mühltroff books have a gap from 1579 to 1595. Jobst's burial in 1583 could help too, if the entry names his sons. "+Lp+"Thierbach's church books begin in 1579."
assert 'March 8, 1662' in G['3072'][2];G['3072'][2]="Caspar's baptism at Pausa, 1662, naming both parents."
save()
s=open('ancestry-research-instructions.md').read();i=s.index('**From the parish, by letter (December 29, 2026).');j=s.index('7. Pausa: baptism of Johann Zisch, about 1640 to 1650 (3076, 6153).')
s=s[:i]+"""**From the parish, by letter (December 29, 2026). Best next step on this line.** A list printed around 1901 gives the year the registers begin, parish by parish, for the Kingdom of Saxony: Thierbach 1579 (no marriages 1602 to 1605), Pausa 1586, Mühltroff 1577 (marriages 1576). None is among the parishes the Saxon church archive had filmed by January 2026. The "Thierbach, Leipziger Land" on that list is another village. The list shows what existed around 1901, not what survives. A draft letter in German is in `research/runs/2026-12-29-pausa/letter.md`. What to ask for, best first:
1. Thierbach: death or burial of Jobst Undeutsch, miller at Wallengrün, 1583 (24576). Günter Steiniger cites the church book for it, so the page may well survive.
2. Pausa: marriage of Michael Hase and Catharina Hadlich, January 31, 1592, by the online tree (12290, 12291). Then the baptism of their daughter Anna, November 2, 1592, by the same tree.
3. Thierbach: baptism of Gall Undeutsch, May 5, 1584 by the online tree. It may name his mother (12289). The tree has him born at Unterreichenau, so he may not be in this book.
4. Thierbach: marriage of Gall Undeutsch the elder, 1579 by the online tree, perhaps to Catharina Kemnitz. That could be just too early for the book.
5. Pausa: baptism of Caspar Undeutsch, 1662, perhaps March 8 (we don't know where that day comes from), for his mother and Simon (3072, 3073).
6. Pausa: marriage of Lorenz Hase and Maria Düntzsch, before January 1618, if they married there (probably 12306, 12307).
"""+s[j:];open('ancestry-research-instructions.md','w').write(s)
edit(D+'notes.md',
("Its own words (page 72 or so, machine text only): the years","The introduction to the list says (machine-read text at archive.org; we haven't saved that page): the years"),
("Kai Hering read Jobst's death in the Thierbach church book, by our note, which suggests that book is still there.","Günter Steiniger took Jobst's death from the Thierbach church book, as Kai Hering reports. That suggests the book was still there in modern times, though we don't know when or how he read it. The church was destroyed in April 1945, so ask."),
("**Not found:**","**Corrected after the claim check:** the marriage of Michael Hase and Catharina Hadlich is January 31, 1592, by the online tree, so it could well be in the Pausa book. First written here as too early.\n\n**Not found:**"))
edit(D+'letter.md',
("# Letter to the parish of Pausa and Thierbach (a draft for Tim. Not sent)","# Letter to the parish office for Pausa and Thierbach (a draft for Tim. Not sent)\n\nCheck whether one office answers for both."),
("In der Liste der verfilmten Gemeinden (Januar 2026) habe ich beide nicht gefunden.","In der Liste der verfilmten Kirchgemeinden des Landeskirchlichen Archivs (Januar 2026) habe ich Pausa und Thierbach im Vogtland nicht gefunden. Einige Daten unten stammen aus einem Online-Stammbaum und sind nicht belegt; sie sind mit * gekennzeichnet."),
("1. Begräbnis von Jobst Undeutsch, Müller in Wallengrün, 1583\n2. Taufe von Gall (Gallus) Undeutsch, um 1584, mit dem Namen der Mutter\n3. Trauung von Gall Undeutsch dem Älteren, etwa 1579 bis 1584, vielleicht mit Catharina Kemnitz",
 "1. Tod oder Begräbnis von Jobst Undeutsch, Müller in Wallengrün, 1583\n2. Taufe von Gall (Gallus) Undeutsch, um den 5. Mai 1584*. Ist die Mutter genannt?\n3. Trauung von Gall Undeutsch dem Älteren, um 1579*, vielleicht mit Catharina Kemnitz"),
("4. Taufe von Anna Hase, Tochter des Michael Hase, um 1592\n5. Taufe von Caspar Undeutsch, 8. März 1662\n6. Trauung von Lorenz Hase und Maria Düntzsch, vor Januar 1618\n",
 "4. Trauung von Michael Hase und Catharina Hadlich, 31. Januar 1592*, und Taufe ihrer Tochter Anna, um den 2. November 1592*\n5. Taufe von Caspar Undeutsch, 1662, vielleicht am 8. März*\n6. Trauung von Lorenz Hase und Maria Düntzsch, vor Januar 1618, falls sie in Pausa getraut wurden\n"),
("Schon die ersten beiden Einträge würden mir sehr helfen.","Schon die Einträge 1 und 4 würden mir sehr helfen."),
("I didn't find either on the list of filmed parishes (January 2026).","I didn't find Pausa or Thierbach in the Vogtland on the Saxon church archive's list of filmed parishes (January 2026). Some dates below come from an online tree and aren't proven; they're marked with *."),
("(The seven entries, as above.)","\n\nThierbach:\n1. Death or burial of Jobst Undeutsch, miller at Wallengrün, 1583\n2. Baptism of Gall (Gallus) Undeutsch, about May 5, 1584*. Is his mother named?\n3. Marriage of Gall Undeutsch the elder, about 1579*, perhaps to Catharina Kemnitz\n\nPausa:\n4. Marriage of Michael Hase and Catharina Hadlich, January 31, 1592*, and baptism of their daughter Anna, about November 2, 1592*\n5. Baptism of Caspar Undeutsch, 1662, perhaps March 8*\n6. Marriage of Lorenz Hase and Maria Düntzsch, before January 1618, if they married at Pausa\n7. Baptism of Johann Zisch, son of Hans Zisch, about 1640 to 1650"),
("Even the first two would help me a lot.","Even entries 1 and 4 would help me a lot."))
