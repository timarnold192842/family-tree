"Anna Hase was Simon Undeutsch's mother: proven after a blind reading. Run once, December 27, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
F['GR']['6145']=[4,"On August 31, 1653 Gall Undeutsch's widow sold her land to \"her children,\" and Simon is one of the five named. A page of 1658 looks back to that same sale and calls the widow Anna. A second reader, not told the names we hoped for, read both the same way. Anna Hase is the only wife of Gall we know of, married to him by 1612. Part of the 1653 page is too blotted to read.",'']
F['E']['6145'][0]=max(F['E']['6145'][0],3)
for r in F['P']:
    if r[0]==6145:r[4]+=" In 1653 the work had got too hard for her, and she sold her land to her five children for 100 gulden. She didn't ask for the money. They were to bring her grain every year on St. Martin's Day instead."
F['GR']['98516'][1]='The Pausa town book of 1574 calls Caspar Seusel "his son." In 1587 Caspar Seus pays his stepmother, Katharina, what the late mayor Hans left her. That page writes Hans both as Seus and as Seussel, which ties the two spellings together.'
n=0
for c in S:
    if c['key']=='ᒧ':c['facts'].insert(1,'The same day Gall\'s widow, with Mayor Wolfgang Hase as her guardian, sold her land to her children for 100 gulden: Caspar, Hans, Simon, Gall and Margaretha. They were to give her grain every St. Martin\'s Day in place of interest. Five gulden were set aside for the son of another daughter, Catharina.');n+=1
    if c['key']=='ᓈ':c['facts'].insert(2,'In July 1587 Katharina, second wife of the late mayor, said that her stepson Caspar had paid her the 31 gulden Hans had left her.');c['date']='1574 and 1587';n+=1
assert n==2;save()
edit('src/old/page.html',("In 1653 she sold her land to her children. She lent","In 1653 the work had got too hard for her, and she sold her land to her five children. Instead of interest, they were to bring her grain every St. Martin's Day. She lent"))
