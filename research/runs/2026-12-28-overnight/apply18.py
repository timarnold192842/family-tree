"Peter Zoellmann of Klein Radowisk. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
k=free_keys(1)[0]
card(k,"Protestant marriages at Gollub, 1827 to 1842: Peter Zoellmann's daughters",'Geneteka, an index made by volunteers from the church books','1827 to 1842','https://geneteka.genealodzy.pl/',
 ["Four brides named Zoellmann, all of Klein Radowisk, are indexed as daughters of Peter Zoellmann and Anna Klietz: Anna (1827), Eva (1832), Luise (1840) and Gottliebe (1842).","By their ages they were born from about 1808 to 1823. A Michael born in 1826 could be the next child, but no row names one.","People named Maschke lived in the same village.","To find them, choose Kujawsko-pomorskie, then the parish Golub (ewang.). We've read the index, not the church book."],['84','42','43'])
for r in F['P']:
    if r[0]==84:
        a="Michael's death certificate calls his father M. Zoellman, so Peter is in doubt.";assert a in r[4]
        r[4]=r[4].replace(a,"An index to the marriages at Gollub does have a Peter Zoellmann at Klein Radowisk, with his wife, Anna Klietz, and four daughters born from about 1808 to 1823. Michael, born in 1826, could be their next child, but no record we've seen says so. His death certificate calls his father M. Zoellman.")
F['E']['84']=[1,k]
F['GR']['84']=[2,"A Peter Zoellmann lived at Klein Radowisk with a wife and daughters of the right ages, by an index of marriages at Gollub. The family's online tree makes him Michael's father and gives that village. Nothing we've read names Michael as his son, and another Michael Zöllmann was farming nearby in 1878.","Michael's baptism, April 14, 1826, in the Gollub church book, naming his parents."]
save();print(k)
