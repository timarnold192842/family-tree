"Bob and Barbara Lee's Texas addresses and Peter's in 1978, added with Tim's yes. Run once, after apply15."
import json,sys;sys.path.insert(0,'scripts')
from records import *
k=free_keys(1)[0]
card(k,'U.S. Public Records Index: Robert and Barbara Lee, Texas','Ancestry. We hold only our notes of it','1979 to 2020','https://www.ancestry.com/search/collections/62209/records/22477968',["Robert O. Lee Jr.: 165 Palisades Drive, apartment 201, Universal City, 1979 to 2010; 8227 Bent Meadow Drive, Converse, 1992 to 2020; 7718 Grass Hollow Street, Live Oak, 2001 to 2006.","Barbara R. Lee is listed at the first two as well, and at 3102 Stoney Grove, San Antonio, 1993 to 1994.","The dates overlap. Lists like this can keep an old address going for years, so they don't show when anybody moved."],['k6','k7'])
save()
p='data/land.json';t=open(p,encoding='utf-8').read();L=json.loads(t);S={s['id']:s for s in L['spots']}
S['tree'].update(p=['k4','k5','k2'],y=[1972,1978],x="Stig and Britta Annestrand's home in 1972, when he applied to be a citizen. Two neighbors on the street were his witnesses. Peter was living here in June 1978, when he applied too.",src=S['tree']['src']+['1978-06-06-petition-peter-annestrand'])
def H(id,n,lat,lon,p,y,x,adr):L['spots'].append(dict(id=id,k='House',n=n,f='l',at=[lon,lat],p=p,y=y,near=0,x=x,adr=adr,src=[k]))
H('palisades','165 Palisades Drive, Universal City',29.555678,-98.320087,['k6','k7'],[1979,2010],"Bob and Barbara Lee both have this address, apartment 201, in an index of public records. It gives 1979 to 2010, but lists like that can keep an old address going for years.",'165 Palisades Dr, Universal City, TX 78148')
H('bentmeadow','8227 Bent Meadow Drive, Converse',29.493328,-98.322638,['k6','k7'],[1992,2020],"Bob Lee's address from 1992 to 2020, by an index of public records. He died in Converse in August 2020. Barbara is listed here too, though they divorced in January 1992, so we can't say when she lived here.",'8227 Bent Meadow Dr, Converse, TX 78109')
H('stoney','3102 Stoney Grove, San Antonio',29.562296,-98.441185,['k7'],[1993,1994],"Barbara Lee's address in 1993 and 1994, by an index of public records. That was just after the divorce.",'3102 Stoney Grove, San Antonio, TX 78247')
H('grasshollow','7718 Grass Hollow Street, Live Oak',29.541951,-98.33573,['k6'],[2001,2006],"An index of public records has Bob Lee at this address from 2001 to 2006. The same index has him in Converse in those years, so he may not have lived here.",'7718 Grass Hollow St, Live Oak, TX 78233')
D=lambda x:json.dumps(x,ensure_ascii=False);i=t.index('"spots": [')
open(p,'w',encoding='utf-8').write(t[:i]+'"spots": [\n  '+',\n  '.join(map(D,L['spots']))+'\n ],\n "lost": [\n  '+',\n  '.join(map(D,L['lost']))+'\n ]\n}\n')
edit('AGENTS.md',("Leave out anywhere a living person may still be.","Leave out anywhere a living person may still be, unless Tim says yes. He did for Bob and Barbara Lee's Texas addresses and Peter's in 1978."))
edit('docs/PUBLISHING.md',("- [ ] Sources `t`,",f"- [ ] Houses in `data/land.json`: `palisades`, `bentmeadow`, `stoney`, `grasshollow` and their source `{k}`, because somebody living may still be there, and Peter (`k2`) in `tree`\n- [ ] Sources `t`,"))
