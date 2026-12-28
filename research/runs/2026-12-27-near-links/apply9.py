"Parishes: the data, five church pictures, two corrections. Run once, after the Parishes branch is merged."
import json,os
from PIL import Image
D='research/runs/2026-12-27-near-links/parishes/'
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();per=json.loads(raw);have={x['file'] for x in per}
for f in json.load(open(D+'finds.json')):
    if not f.get('file'):continue
    n=os.path.basename(f['file']);assert n not in have
    im=Image.open(D+f['file']).convert('RGB');im.thumbnail((2400,2600));im.save('capture/period/'+n,quality=86)
    mk='' if f['maker']=='Unknown' else f['maker'].rstrip('.')+'. '
    per.append(dict(file=n,date=f['date'],title=f['title'],kind=f['kind'],text=f['text'],people=f['people'],place=f['place'],source=mk+f['source'],url=f['url'],licence=f['licence'],regions=[],original='',english='',unsure=''))
h=next(x for x in per if x['file']=='1922-husby-church-dal-river.jpg')
h.update(date='Between 1922 and 1957',title='Husby church by the Dal river',text='Husby church by the Dal river. The archive dates this set of pictures 1922 to 1957. Frida Karlsson grew up at Ytternora in this parish, and she married Erik August Johansson in Husby on January 31, 1924.')
open(P,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,**(dict(indent=1) if raw[:300].count('\n')>=2 else {}))+('\n' if raw.endswith('\n') else ''))
Q='capture/records/records.json';raw=open(Q,encoding='utf-8').read()
for x,y in(('nach vorausgegangenem Aufgebot dahier ... und zu Schotten','nach vorausgegangenem Aufgebot dahier durch oeffentlichen Anschlag vom 31. August bis 14. September 1875 und zu Schotten'),('Banns were posted here and called three times','Banns were posted here from August 31 to September 14, 1875, and called three times')):
    assert raw.count(x)==1,x;raw=raw.replace(x,y)
open(Q,'w',encoding='utf-8').write(raw)
d=json.load(open(D+'parishes.json'));json.dump(d,open('data/parishes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(d),'parishes')
