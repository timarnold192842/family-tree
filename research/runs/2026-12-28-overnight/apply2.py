"Corrections from the first set of census transcriptions (census-a). Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
def rep(f,k,a,b):
    r=next(r for r in R if r['file']==f)
    if k=='note':
        g=[g for g in r['regions'] if a in g['note']];assert len(g)==1,(f,a);g[0]['note']=g[0]['note'].replace(a,b);return
    assert r[k].count(a)==1,(f,k,r[k].count(a),a);r[k]=r[k].replace(a,b)
rep('1810-census-lancaster-countryman.jpg','note','The 3 at the far right is probably the number of people enslaved there.',"His row has no number in the last column, so nobody enslaved. The rows slope upward, and the 3 at the far right belongs to John Carnahan, one line down.")
rep('1860-07-23-census-cass-andrew-countryman.jpg','source','page 63','page 62')
rep('1860-07-23-census-cass-countryman.jpg','text','The ages fit John F. and Margaret very well, and so do the birthplaces.',"The parents' ages fit John F. and Margaret very well, and so do the birthplaces. The children fit less well.")
rep('1840-census-peter-crow-rabun-county.jpg','text',"The second boy isn't with them there.","The page of 1850 ends with Margaret, so we can't say yet whether the second boy was still with them.")
save()
