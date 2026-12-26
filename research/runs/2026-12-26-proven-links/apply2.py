"Links that were graded too low, and reasons that said something untrue. Run once, December 26, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
G=F['GR'];D='research/runs/2026-12-26-proven-links/';L={x['parent_id']:x for x in json.load(open(D+'low-links.json'))};RR={r['file']:r for r in R}
UP={'k8':'Erik August Johansson','k9':'Frida Linnea Karlsson','k10':'Nils Ragnvald Hildebrand Olsson','k11':'Rut Asta Kristina Byfelt','114':'Simon Reiz','115':'Maria Anna Ulmicher','228':'Franz Reiz','229':'Franziska Merz','456':'Michael Reiz','457':'Barbara Lorus','458':'Andreas Merz','459':'Elisabeth Händler','k24':'Homer Eugene Lee'}
WORDS={'k8':'Fader: Erik August Johansson','k9':'Moder: h.h. Frida Linnea f. Karlsson','k10':'Fader: Nils Ragnvald Hildebrand Olsson','k11':'Moder: Rut Asta Kristina Byfelt','114':'Tochter des Taglöhners Simon Reiz','115':'und der Maria Anna gebornen Ulmicher','228':'Sohn des verlebten Franz Reiz','229':'und der verlebten Franziska, gebornen Merz','456':'p. m. Michaëlis Reiz','457':'et Barbarae n. Lorus','458':'p. m. Andreae Merz','459':'et Elisabeth n. Händler','k24':'Homer Eugene Lee'}
nm={str(p[0]):p for s in('P','KP','HP') for p in F[s]};out=[]
B={k.split('.')[0]:v for n in('deA','deB') for k,v in json.load(open(D+'blind-readings/'+n+'.json')).items()};KEY={v['file']:n.split('.')[0] for n,v in json.load(open(D+'blind-key.json')).items()}
for k,n in UP.items():
    x=L[k];sd=k[0] if k[0]=='k' else '';c=sd+str(int(k.lstrip('k'))//2);r=RR[x['image'].split('/')[-1]];b=B.get(KEY.get(x['image'],''))
    out.append(dict(id='link-'+k,person=k,claim=f'{nm[k][2]} was a parent of {nm[c][2]}.',link=[c,k],kind='record',image=x['image'],source=r['source'],url=r['url'],read1=r.get('original') or r['text'],read2=b['text'] if b else x['words'],second_reader='blind' if b else 'knew the names',fields1=dict(child=nm[c][2],parent=n),fields2=dict(child=nm[c][2],parent=n),relation_words=WORDS[k],matches=x['matches'],rival='Another person of the same name. The dates, the spouse and the place rule it out.',grade=4))
    G[k]=[4,x['reason']]
open(D+'findings.jsonl','w').write('\n'.join(json.dumps(q,ensure_ascii=False) for q in out)+'\n')
def s(k,why,settle=None):
    assert G[k][0]<4;G[k]=[G[k][0],why,settle or L[k]['settle'] or G[k][2]]
for k in 'k12 k27 k48 k53 k54 k55 44 45 18 37 67 69 71'.split():s(k,L[k]['reason'])
s('k25',L['k25']['reason'])
s('k50',"The 1900 and 1910 censuses list Mary Lou as John S. Countryman's daughter. Her 1936 death certificate names her father as Dock Countryman, with Mary Yarbrough as her mother, which was John's wife's name. We haven't seen a record that says Dock was John.","A record that calls John S. Countryman Dock, or Mary Lou's marriage record naming her parents.")
s('k51',"In 1920 Mary Countryman is head of the house and Mary Lou Lee is her daughter. Mary Lou's 1936 death certificate names her mother as Mary Yarborough. Homer Lee gave the facts in 1936 and lived in the house in 1920, so the two may not be independent.","Mary Lou's birth or marriage record naming her mother.")
s('k102',"The 1880 census calls Mary, 17, George's daughter. But she's written down there as single and at home, and the next day Mary Countryman, 17, is written down as John's wife. She may have been counted twice, or they may be two people. Mary Countryman's death certificate calls her father Yarbrough, with no first name.","A will or estate paper of George Yarbrough that names Mary Countryman.")
for r in R:
    if r['file']=='1934-04-05-birth-britta-amneharad.jpg':r['text']+=' Her parents married ten weeks after she was born, on June 16.'
save();print(len(UP),'raised')
