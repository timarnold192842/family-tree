"""Add checked story pictures. Run: python add.py <folder> <story,story,...> [--fix story=field=value ...]
Reads finds.json in that folder. New pictures go to capture/period. The picture goes first in the story's list."""
import sys,json,os,re;sys.path.insert(0,'scripts')
from PIL import Image
fold,want=sys.argv[1],sys.argv[2].split(',');D=f'research/runs/2026-12-27-near-links/story-pics/{fold}/'
over=json.load(open(D+'fixes.json')) if os.path.exists(D+'fixes.json') else {}
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();per=json.loads(raw);have={p['file'].rsplit('.',1)[0] for p in per}
A='data/app.json';ar=open(A,encoding='utf-8').read();app=json.loads(ar);docs={x['id'] for x in json.load(open('data/documents.json'))}
F=json.load(open(D+'finds.json'));done=[]
page=open('src/old/page.html',encoding='utf-8').read();fam=json.load(open('data/family.json'));ST=fam['ST']
for f in F:
    s=str(f['story'])
    if s not in want or s in done:continue
    f.update(over.get(s,{}));assert f'id="story-{s}"' in page,s
    h=f.get('or_held')
    if h:h=h.rsplit('.',1)[0] if h.endswith(('.jpg','.png')) else h;assert h in have|docs,h;i=h
    else:
        n=os.path.basename(f['file']);i=n.rsplit('.',1)[0];assert i not in have,i
        im=Image.open(D+n).convert('RGB');im.thumbnail((2400,2600));im.save(f'capture/period/{i}.jpg',quality=86)
        ppl=[k for k,v in ST.items() if s in [str(x) for x in v]];ppl=[int(k) if k.isdigit() else k for k in ppl];assert ppl,s
        src='. '.join(x.strip().rstrip('.') for x in (f.get('maker') or '',f.get('source') or '') if x and x.strip())
        assert f['licence'] and f['url'].startswith('http'),s
        per.append(dict(file=i+'.jpg',date=f['date'],title=f['title'],kind=f.get('kind') or 'Print',text=f['text'],people=ppl,place=f['place'],source=src,url=f['url'],licence=f['licence'],regions=[],original='',english='',unsure=f.get('unsure','')));have.add(i)
    e=app['story'].setdefault(s,{});d=[x for x in e.get('docs',[]) if x!=i];e['docs']=(d+[i]) if f.get('last') else ([i]+d);done.append(s)
miss=set(want)-set(done);assert not miss,miss
lay=dict(indent=1) if raw[:300].count('\n')>=2 else {}
open(P,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,**lay)+('\n' if raw.endswith('\n') else ''))
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(ar),ensure_ascii=False,**kw).strip()==ar.strip():open(A,'w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if ar.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
print(len(done),'stories')
