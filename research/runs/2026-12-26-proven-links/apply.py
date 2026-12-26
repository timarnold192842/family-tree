"What the check of the proven links changed. Run once, December 26, 2026."
import sys,csv,json;sys.path.insert(0,'scripts')
from records import *
G=F['GR'];old={k:list(v) for k,v in G.items()}
def g(ks,grade,why,settle=''):
    for k in ks.split():assert G[k][0]==4,k;G[k]=[grade,why,settle] if settle else [grade,why]
CARD="A typed family card made from the Neuendettelsau church books names both parents, and lists a Georg born August 21, 1828. We have the typed card, not the page of the church book."
g('64 65',3,CARD,"John George's baptism, August 1828, in the Neuendettelsau church book.")
g('152',3,"A typed copy of a 1777 list has Christian, 14, at home on Erdmann's farm. We haven't seen the list itself, and the study that goes with it warns that two men of this name could be mixed up.","The 1777 list itself, or Christian's baptism about 1763.")
g('352',3,"A typed copy of his 1819 will names his son Robert and makes him an executor. We haven't seen the will itself.","The will, AP/G/7582, at Kresen Kernow in Cornwall.")
g('1408',3,"A typed copy of his 1755 will names his sons Robert, Richard, Abraham, Joseph and Isaac. We haven't seen the will itself.","The will, AP/G/7071, at Kresen Kernow in Cornwall.")
g('h87',3,"Amanda's death certificate names her mother as Louisa Bullard. Her daughter gave the facts in 1939, 88 years after the birth, and we have no other record that says so.","The 1860 census of Alabama for Jesse and Louisa Gray with a daughter Amanda, about 9.")
g('k101',3,"No record we've read names her as John's mother. In 1870 he was 8 and in her house with James. James's death certificate names Margaret Crow as his mother, and in 1880 John lived next door to her.","John S. Countryman's death certificate, or any record naming his mother.")
g('h27',3,"She was Clarence's wife in the 1910 census, with two children born and two living, and Walter and Edna are the two at home. The census says how each child is related to Clarence, not to her. The marriage license gives her maiden name.","Edna's birth or marriage record, naming her mother.")
IX="We have the index, not the page."
g('k18 k19',3,"The 1910 census index has Frida, 8, with Karl Johan Andersson and Anna Maria Karlsdotter at Ytternora, and she married from there in 1924. "+IX,"Frida's birth entry, May 9, 1902, in the Husby church book.")
g('k20 k21',3,"The 1930 census index has Nils, 19, as the oldest of six children of Karl Ragnar and Elin Maria Olsson at Haga, and he married from there in 1934. "+IX,"Nils's birth entry, May 16, 1911, in the Rudskoga church book.")
g('k23',3,"Two census indexes agree. In 1910 Rut is a baby with her unmarried mother, Gunhilda. In 1930 she is Gunhilda's daughter from before the marriage. We have the indexes, not the pages.","Rut's birth entry, June 12, 1910, in the Mariestad church book.")
# still proven, better reasons
g('k16 k17',4,"The 1910 household book page lists Erik August, born 1898 in Garpenberg, as the son of Johan Jansson and his wife Anna Erika Eriksson. The 1900 census index has him with them at 2, and he married from the same farm in 1924.")
g('68',4,"Thomas's 1915 death certificate names his father as Mike Kolb. The 1870 census has Thomas, 24, in Michael's house, and in 1880 they lived next door to each other.")
g('k26',4,"The 1920 census calls Lucile M., 3, the daughter of Ed Powell. Her sister Maude's obituary in 1942 calls Mrs. Robert Lee her sister, which ties Lucile to Mallie.")
BK="The History of Bay County, page 680, says John M. Arnold is a son of John G. and Anna B. (Zill) Arnold. The index to his 1890 marriage gives the same parents."
g('32 33',4,BK)
g('16 17',4,"Three records agree. His death certificate in 1937 names John M. Arnold and Maria Kolb, and so do the 1905 History of Bay County and the index to his 1917 marriage.")
g('34 35',4,"The History of Bay County, page 681, says Maria Kolb is a daughter of Thomas G. and Margaret (Gerhaenser) Kolb. The index to her 1890 marriage gives the same parents.")
g('h42',4,"Louisa's death certificate names G. W. Lindsey as her father, and the 1880 census calls her his daughter. The 1870 census has her at two months with Amanda, though the clerk wrote the husband's name as Jno W.")
save()
with open('research/runs/2026-12-26-proven-links/audit.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['id','name','old grade','new grade','checked by Tim','old reason','new reason'])
    nm={str(p[0]):p[2] for s in('P','KP','HP') for p in F[s]}
    for k,v in old.items():
        if v[0]==4:w.writerow([k,nm[k],4,G[k][0],'yes' if k in F['CK'] else '',v[1],G[k][1] if G[k]!=v else ''])
