"Corrections from the census-b transcriptions (the 1880 Powell name waits for a blind reading). Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
def rep(f,k,a,b):
    r=next(r for r in R if r['file']==f)
    if k=='note':
        g=[g for g in r['regions'] if a in g['note']];assert len(g)==1,(f,a);g[0]['note']=g[0]['note'].replace(a,b);return
    assert r[k].count(a)==1,(f,k,r[k].count(a),a);r[k]=r[k].replace(a,b)
rep('1910-04-16-census-aragon-countryman.jpg','text','This is the last record we have of John.',"This is the last census that lists John.")
rep('1920-01-17-census-aragon-lee-countryman.jpg','note',"They could be Mary's sons too, but the page doesn't say.","The page doesn't say so, but other records do: they were Mary's sons Howard and Coley.")
save()
