"Fixes from claims-1. Run once."
import sys,json;sys.path.insert(0,'scripts')
from records import *
rec={r['file'][:-4]:r for r in R}
C=json.load(open('research/runs/2026-12-28-genealogybank/claims-1/claims.json'))
def sub(o,k,a,b):assert o[k].count(a)==1,(a,o[k].count(a));o[k]=o[k].replace(a,b)
def row(i):return next(x for s in('P','KP','HP') for x in F[s] if str(x[0])==i)
G=F['GR'];st=[]
for c in C:
    w,a,b=c['where'],c['now'],c['replace_with']
    if w.startswith('record '):
        n,q=w[7:].split(', ');sub(rec[n],q,a,b)
    elif 'note' in w and 'unsupported' not in c['kind']:sub(row(w.split()[-2].strip(',')),4,a,b)
    elif w.startswith('story'):st.append((a,b))
    elif 'h19' not in w and 'GR' in w:sub(G[w.split()[2].strip(',')],1,a,b)
sub(row('10'),4,'He died there on December 28, 1979, and his obituary names his wife as Evelyn. ','He died there on December 28, 1979, and his obituary names his wife as Evelyn. His middle name, Walter, comes from the tree. The papers give only the W. ')
G['h19']=[3,"Her 1936 obituary names Mrs. J. L. Hillman, of Avera, as her daughter. The marriage index for Wilkes County, Georgia, has J. L. Hillman marrying Agnes Butler in 1922. The memorial page of Eric Butler, a son in the obituary, has Agnes Butler Hillman as his sister. But the obituary doesn't call her Agnes, and it reads as if Avera were in Georgia. Ours lived in Mississippi.","The 1922 marriage record of J. L. Hillman and Agnes Butler, Wilkes County, or Agnes in the 1910 census with her parents."]
sub(rec['1936-06-06-obituary-mary-standard-butler'],'text',"That's Agnes, who had married","That's very probably Agnes, who had married")
save();edit('src/old/page.html',*st)
edit('research/runs/2026-12-28-genealogybank/notes.md',("- **Mary Standard to Agnes Butler (h19 to h9): probable to proven.** The obituary has \"Mrs. J. L. Hillman, Avera\" as a daughter, and the 1922 marriage index has J. L. Hillman and Agnes Butler. Benjamin (h18) stays probable.","- **Mary Standard to Agnes Butler (h19 to h9): better supported, still probable.** The obituary has \"Mrs. J. L. Hillman, Avera\" as a daughter, and the 1922 marriage index has J. L. Hillman and Agnes Butler. But it reads like Avera, Georgia, and ours lived in Mississippi. I'd raised it to proven, told Tim so, and took it back after the claim check."))
print('ok',len(C),len(st))
