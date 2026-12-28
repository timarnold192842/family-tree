"Put texts/*.txt into the data. Safe to run again. From the project folder: .venv/bin/python research/runs/2026-12-27-transcriptions/merge.py"
import json,glob,os,re,sys
H=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.join(H,'..','..','..'))
T={}
for f in glob.glob(H+'/texts/*.txt'):
    s=open(f,encoding='utf-8').read();u='';e=''
    assert not re.search(r'\b\d{3}-\d{2}-\d{4}\b',s),f
    if '\n=== UNSURE' in s:s,u=s.split('\n=== UNSURE',1)
    if '\n=== ENGLISH' in s:s,e=s.split('\n=== ENGLISH',1)
    T[os.path.basename(f)[:-4]]=(s.strip(),e.strip(),u.strip())
left=set(T)
for p in('capture/records/records.json','capture/sources/sources.json','capture/marks/marks.json'):
    if not os.path.exists(p):continue
    raw=open(p,encoding='utf-8').read();L=json.loads(raw);n=0
    for r in L:
        k=(r.get('file') or '').split('/')[-1].rsplit('.',1)[0]
        if k in T:
            o,e,u=T[k];left.discard(k);old=r.get('unsure','') or ''
            new=dict(original=o,english=e or r.get('english',''),unsure=old if not u or u in old else (old+' '+u).strip())
            if any(r.get(a,'')!=b for a,b in new.items()):r.update(new);n+=1
    if n:
        ln=raw.split('\n')[1];open(p,'w',encoding='utf-8').write(json.dumps(L,ensure_ascii=False,indent=len(ln)-len(ln.lstrip()))+('\n' if raw.endswith('\n') else ''))
    print(p,n,'changed')
print(len(T),'texts.','NO HOME: '+str(sorted(left)) if left else '')
