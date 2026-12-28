"Corrections to data/parishes.json from the claim checker. Run once."
import json
D='research/runs/2026-12-27-near-links/';p='data/parishes.json';P=json.load(open(p,encoding='utf-8'));G={g['id']:g for g in P}
K=json.load(open(D+'claims-parishes/findings.json'));K=K if isinstance(K,list) else K['findings'];n=0
for i,f in enumerate(K):
    if i in(18,19,20) or i>=65:continue
    g=G[f['parish']]
    if i==21:g['faith']='evangelical';g['note']="Erfurt was in Prussia, where the Lutheran and Reformed churches were joined from 1817. The record only says Protestant. The pin is on the middle of the city.";n+=1;continue
    w=f['now'];m=[e for e in g['people'] if str(e['id'])==str(f['person']) and all(str(e.get(k,''))==str(w[k]) for k in('what','date','sure') if k in w)];assert len(m)==1,(i,f['parish'],f['person'],len(m))
    if f['action']=='remove line':g['people'].remove(m[0])
    else:
        assert set(f['change'])<=set('what date sure source note faith'.split()),f['change'];m[0].update(f['change'])
        assert m[0].get('faith','')=='',f
    n+=1
def note(i,x,y):
    assert G[i]['note'].count(x)==1,(i,x);G[i]['note']=G[i]['note'].replace(x,y)
note('st-dennis',"after most of our people's baptisms here. The books begin in 1687.","after all of our people's baptisms here. The baptisms start in earnest in 1687.")
note('mill-creek','They called themselves Old School, or Primitive, Baptists.',"Josiah Lindsey's obituary calls it an Old School Baptist church.")
note('louisville-baptist','He was its pastor in his last years.','He was its pastor.')
for g in P:
    for e in g['people']:
        if e.get('note'):e['note']=e['note'].replace("From the archive's census index, which was copied from the church's household books.","From the archive's typed index to the census. The census was copied from the church's household books.")
P=[g for g in P if g['people']]
json.dump(P,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(n,'changes;',len(P),'parishes,',sum(len(g['people']) for g in P),'lines,',len({e['id'] for g in P for e in g['people']}),'people')
