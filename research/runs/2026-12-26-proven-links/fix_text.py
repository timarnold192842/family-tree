"Apply checked text corrections to records.json: python fix_text.py fixes.json overrides.json"
import json,sys
fx=json.load(open(sys.argv[1]));ov={int(k):v for k,v in json.load(open(sys.argv[2])).items()}
p='capture/records/records.json';raw=open(p,encoding='utf-8').read();R=json.loads(raw);by={r['file']:r for r in R};n=0
for i,x in enumerate(fx):
    o=ov.get(i,{})
    if o is None:print('skip',i);continue
    r=by[x['image'].split('/')[-1]];new=o.get('fix',x['fix']).strip();old=x['ours'].strip();f=x['field'].split()[0]
    if o.get('unsure'):r['unsure']=((r.get('unsure') or '')+' '+o['unsure']).strip()
    if o.get('only_unsure'):n+=1;continue
    if f=='region':
        hit=[(g,q) for g in r['regions'] for q in('label','note') if old in g[q]];assert len(hit)==1,(i,old,len(hit));g,q=hit[0];g[q]=g[q].replace(old,new)
    else:
        assert (r.get(f) or '').count(old)==1,(i,f,old,(r.get(f) or '').count(old));r[f]=r[f].replace(old,new)
    n+=1
open(p,'w',encoding='utf-8').write(json.dumps(R,ensure_ascii=False,indent=None if raw[:300].count('\n')<2 else 1));print(n,'applied')
