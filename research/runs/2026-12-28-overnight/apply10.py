"Fixes from the second claim check (claims-2.md). Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
rec={r['file'][:-4]:r for r in R}
def rep(f,a,b,k='text'):
    r=rec[f];assert r[k].count(a)==1,(f,a[:50],r[k].count(a));r[k]=r[k].replace(a,b)
def note(i,a,b):
    for r in F['P']+F['KP']+F['HP']:
        if str(r[0])==i:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b);return
    raise SystemExit(i)
INV="Caroline, Jerry, Hannah, Lewis, Louisa, Julia, Lucinda, Eliza, Oliver, Frank, Hulda, Wesley, Sarah, Harvey, Mary, Burrell, Sam, Harriet, Nace and Bob"
OLD="Caroline and her child, Jerry, Hannah, Lewis, Louisa, Julia, Lucinda, Eliza, Oliver, Frank, Hulda, Wesley, Sarah and her child, Harvey, Mary, Burrell, Sam, Harriet and her child, Nace and Bob"
rep('1857-11-06-inventory-henry-yarborough',"They were "+OLD+". With the three children who aren't named, that's 23 people.","They were "+INV+". Caroline, Sarah and Harriet each had a child with them, and the list doesn't name the children. That's 23 people.")
rep('1775-02-09-will-john-james-dupuy-names',"He shared out the people he enslaved among his children, by name","He shared out the people he enslaved among his children and a granddaughter, by name")
rep('1775-02-09-will-john-james-dupuy-names','He gave away their "future increase" too, meaning children not yet born.','In five of the gifts he gave away their "future increase" too, meaning children not yet born.')
rep('1775-02-09-will-john-james-dupuy-names',"That's 29 names.","That's 29 names. The last two pages of the will, 161 and 162, name nobody else.")
L4="The parish list of June 1744 counts the people in each household. John James Dupuy's line has three: himself, Dick and Betty. A John Levilin has five: himself, Jack, Dick, Mary and Nan. He may be Jean Levilain, Susanna's father, who died in 1746."
rep('1744-06-list-of-king-william-parish',L4,"This parish list of June 1744 gives names and a number for each house. John James Dupuy's line has three: himself, Dick and Betty. It leaves out his wife and children, so it was very probably a list for the parish tax. A John Levilin has five: himself, Jack, Dick, Mary and Nan. He may be Jean Levilain, Susanna's father, who died in 1746, or a younger John.")
h='1910-05-14-census-monitor-haberland-kolb-arnold'
rec[h]['title']="Two sisters' households on Kasemeyer Road"
rep(h,"Thomas Kolb, 68, and Margaret, 59.","Thomas Kolb, down as 68, and Margaret, 59.")
rep(h,"It gives Margaret's birthplace","It makes Thomas 68 and has him coming in 1848. Other records make him about 64 and say 1852. It gives Margaret's birthplace",'unsure')
n='1892-portrait-and-biographical-record-john-neumeyer'
rep(n,"So she was very probably a sister","So she was probably a sister")
rep(n,"The book doesn't name her parents,","Margaretta's death certificate gives her mother a different maiden name from Anna Barbara's. The book doesn't name her parents,",'unsure')
W="But census pages and directories have Thomas's daughter Barbara and her husband, Fred Haberland, farming there from 1905 to 1940."
W2="But census pages have Thomas's daughter Barbara and her husband, Fred Haberland, farming next to the Arnolds from 1910 to 1940, and a 1905 directory has an A. B. Haberland with 60 acres in this section."
rep('1916-map-monitor-arnold-kolb',W,W2)
c=0
for s in S:
    for i,f in enumerate(s['facts']):
        if W in f:s['facts'][i]=f.replace(W,W2);c+=1
assert c
note('66','Another daughter, Barbara Maggie, very probably his, married','Barbara Maggie Zill, probably another daughter, married')
note('22','In 1905 he had four acres of his own near his family in Merritt Township.','A typed copy of a 1905 directory has him with four acres near his family in Merritt Township.')
note('h94',"By his son's account","By a printed sketch of his son in 1895,")
save()
edit('src/old/page.html',
 (OLD+". Hannah was the mother",INV+". Caroline, Sarah and Harriet each had a child with them, not named. Hannah was the mother"),
 (OLD+". The will he'd made in 1852",INV+". Caroline, Sarah and Harriet each had a child with them, not named. The will he'd made in 1852"),
 ("The list of his estate five years later has "+OLD+".","They were to go to his daughter Melinda Smith after his wife died. The list of his estate five years later names twenty people: "+INV+". Caroline, Sarah and Harriet each had a child with them. The list doesn't name the children."),
 ("Dick and Betty are in John James Dupuy's household, and Jack, Dick, Mary and Nan are in John Levilin's. The list gives them no surname, and they were very probably enslaved.","Dick and Betty are on John James Dupuy's line, and Jack, Dick, Mary and Nan are on John Levilin's. He may be Susanna's father, or a younger John. The list gives them no surname, and they were very probably enslaved. The register also has Pierre, a Black boy born on December 13, 1729, in the household of a Jean Dupre. We don't know if that was John James Dupuy."),
 ("Robert, 35, and Martha, 32, had Aleck, 14, Harry, 12, Sidney, 8, Quinn, 6, and Charley, 3. Lewis, 36, and Syntha, 30, had Francis, 9, and a baby girl born that May.","In one house were Robert, 35, Martha, 32, Aleck, 14, Harry, 12, Sidney, 8, Quinn, a girl of 6, and Charley, 3. In the next were Lewis, 36, Syntha, 30, Francis, a girl of 9, and a baby girl born that May. They look like two couples with their children, but that census doesn't say how people were related."),
 ("Three are on Henry Yarborough's line in the census of 1830.","Three are on the 1830 census line of a Henry Yarbrough in South Carolina, who was probably ours."),
 ("John James Trabue's will of 1775 passes on at least 22 people. The copy we have gives no names.","John James Trabue's will of 1775 counts out 22 people, four of them for his wife's use, and then divides \"the rest\" among his four youngest children. The copy we have gives no names."),
 ("held sixty or seventy, by his son's account.","held sixty or seventy, by a printed sketch of his son in 1895."),
 ("Marth, a girl. The sheriff advertised her for sale","Marth. The notice calls her a girl but gives no age. The sheriff advertised her for sale"),
 ("Thomas Kolb was 68 and Margaret was 59, and they had been married for 40 years.","Thomas Kolb is down as 68, though he was about 64, and Margaret as 59. They had been married for 40 years."),
 ("on land that belonged to John's father.","on land that had belonged to John Michael's father."),
 ("was already Kasemeyer Road in 1910, after another neighbor's family name.","was already Kasemeyer Road in 1910, and a family of that name farmed beside it."),
 ("farmed there from about 1905 to at least 1940.","farmed there by 1910, and very probably by 1905, and were still there in 1940."))
