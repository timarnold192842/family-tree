# Write FAMILY-HISTORY-FOR-LLM.md: everything found so far, as one plain file any AI chat can read.
import json,os,re,glob,math,datetime
from bs4 import BeautifulSoup as BS
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
F=json.load(open('data/family.json'));S=BS(open('src/old/page.html').read(),'html.parser');TF=json.load(open('data/tree_facts.json'))
def tx(e):
    for a in e.find_all('a',href=True):
        if a['href'].startswith('http') and not a.get('done'): a['done']=1;a.append(f" <{a['href']}>")
    return re.sub(r'\s+',' ',e.get_text(' ')).replace(' .','.').replace(' ,',',').strip()
P=F['P']+F['KP']+F.get('HP',[]);name={str(p[0]):p[2] for p in P};LV={3:'documented',2:'partly documented',1:'tree only'}
sid=lambda k:k[0] if k[0].isalpha() else '';num=lambda k:int(k.lstrip('khsr'));BU=json.load(open('data/burials.json'));PA=json.load(open('data/parishes.json')) if os.path.exists('data/parishes.json') else []
WHO={'':"Tim's ",'k':"Kelly's ",'h':"Elizabeth's "}
def rel(k):
    v=num(k);g=int(math.log2(v));w='mother' if v%2 else 'father'
    return WHO[sid(k)]+(w if g<2 else f'{g-2}x great-grand{w}' if g>5 else 'great-'*(g-2)+'grand'+w)
live={str(p[0]) for p in P if num(str(p[0])) in(1,2,3)}
o=[];w=o.append
w(f"""# Arnold Family Trees: working summary

Generated {datetime.date.today():%B %d, %Y} from the project files by scripts/export_llm.py. Give this file to any AI assistant, or read it yourself.

## How to read this

- The tree belongs to Tim (child of Kevin and Barbara Arnold) and his wife Kelly (daughter of Peter Annestrand and Sharon Lee). It also holds the family of Elizabeth Camber, born Hillman, the mother of Tim's children, Simon and Ruth, whose ids start with h: she is h1, her father h2, her mother h3, and so on.
- Numbers are ahnentafel numbers. Tim is 1. For any person n, the father is 2n and the mother is 2n+1. Kelly's ancestors count the same way with a k in front, and Kelly is k1; Elizabeth's count the same way with an h, and she is h1.
- **Every link is graded** for how well proved it is: PROVEN, PROBABLE, POSSIBLE or UNRESOLVED. The grade is for the link from that person to their child, not for the person. It is given in each entry, with the reason. A grade of PROVEN also says whether a human has checked the proof; until Tim has, it says *unchecked*.
- **Confidence levels.** *documented*: found in a source we read. *partly documented*: some details confirmed, or records cited on Ancestry that we haven't read. *tree only*: from the family's online tree, not matched to another record.
- The grades mean: *PROVEN*, a record we have read names both people and states the relationship, or two independent later records agree. *PROBABLE*, strong evidence but no record states the relationship. *POSSIBLE*, one weak source or somebody else's tree. *UNRESOLVED*, nothing names a parent, or the evidence disagrees with itself.
- This is Tim's private copy (his choice, December 22, 2026), so it can hold details about living people. Take those out before sharing it: see Peter (k2), Thomas and the 1978 records.

## Rules for adding to it

1. Every new claim needs a source someone can open, and an honest confidence level.
2. Same name is not same person. Match at least two of: place, dates, spouse, parents, occupation.
3. If two sources disagree, record both. Don't pick one silently.
4. Online trees copy each other, so ten trees that agree count as one source.
5. Don't fill gaps with guesses. A known gap is useful, and an invented ancestor is not.
6. Grade every new link, and say what the grade rests on. A link can't be PROVEN until a person has read the proof and agreed.
7. A transcript or index is not the record. It can carry a link to PROBABLE, and the register page itself carries it to PROVEN.

## People
""")
w('\n### Tim, Kelly, Elizabeth and the children\n\nAll living. Told by Tim, December 26, 2026. Nothing about them is to be looked up.\n')
for p in [p for p in P if num(str(p[0]))==1]+F.get('CP',[]):w(f"- **{p[0]}. {p[2]}** ({p[3] or 'living'}). {p[4]}")
gens={}
for p in P:
    k=str(p[0])
    if num(k)==1:continue
    gens.setdefault((sid(k),int(math.log2(num(k)))),[]).append(p)
for (kk,g),ps in sorted(gens.items()):
    side={'':'Tim','k':'Kelly','h':'Elizabeth'}[kk]
    w(f"\n### {side}'s side, generation {g}\n")
    for p in sorted(ps,key=lambda p:num(str(p[0]))):
        k=str(p[0]);e=F['E'].get(k) or ([2,'R'] if k in F['REC'] else [1,'t']);fd=F['FD'].get(k) or []
        lv='told to us by the family' if (e[0]==1 and e[1][:1]=='x') else LV[e[0]]
        gr=F.get('GR',{}).get(k) or []
        gt=''
        if gr:
            gt=f"; LINK {['DISPROVEN','UNRESOLVED','POSSIBLE','PROBABLE','PROVEN'][gr[0]]}"
            if gr[0]==4:gt+=' (checked by a person)' if k in set(F.get('CK',[])) else ' (not yet checked by a person)'
        w(f"- **{k}. {p[2]}** ({rel(k)}; {'living' if k in live else p[3] or 'dates not recorded'}; {lv}{gt}). {p[4]}")
        if k in BU:w(f"  - Buried ({BU[k]['sure']}): {', '.join(x for x in(BU[k]['cemetery'],BU[k]['place']) if x)}. Source: {F['Q'][BU[k]['source']][0]}")
        for g in PA:
            for q in g['people']:
                if str(q['id'])==k:w(f"  - Parish ({q['sure']}): {g['name']}, {g['place']} ({g['faith']}). {q['what'].capitalize()}{' '+str(q['date']) if q.get('date') else ''}. {q['note']+' ' if q.get('note') else ''}Source: {F['Q'][q['source']][0]}")
        if gr:
            w(f"  - Why that grade: {gr[1]}")
            if len(gr)>2:w(f"  - What would settle it: {gr[2]}")
        if k in live: continue
        if fd: w(f"  - Exact dates: {' to '.join(x or '?' for x in fd)}")
        ev=[f"{a} {d or 'no date'} {pl}".strip() for a,d,pl in (TF.get(k) or {}).get('events',[]) if a in('BIRT','DEAT','RESI','IMMI','EMIG','NATU','BURI','BAPM','CHR','OCCU')]
        if ev: w(f"  - Tree entries (unchecked): {'; '.join(dict.fromkeys(ev))}")
        src=[F['Q'][c] for c in e[1] if c in F['Q'] and F['Q'][c][1]]
        if src: w('  - Sources: '+'; '.join(f"{a} <{b}>" for a,b in src))
        rc=F['REC'].get(k)
        if rc: w(f"  - Records cited on Ancestry: {'; '.join(dict.fromkeys(x[0] for x in rc))}")
w('\n## Stories\n')
for a in S.select('#stories article'):
    w(f"\n### {a.b.get_text()}: {tx(a.h3)}\n")
    for x in a.select('p'): w(tx(x)+'\n')
    for x in a.select('figcaption li'): w('- Place: '+tx(x))
    if a.small: w('Source: '+tx(a.small)+'\n')
CX=sorted((i for f in glob.glob('research/context-*.json') for i in json.load(open(f))['items']),key=lambda i:i['y'])
w('\n## What was going on around them\n\nHistory of the places and years. The "may have" lines are guesses about our people, not facts.\n')
for i in CX: w(f"- **{i['y'][0]}{'' if i['y'][0]==i['y'][1] else '-'+str(i['y'][1])}, {i['place']}: {i['title']}** {i['text']} {i['touch']} People: {', '.join(str(p)+' '+name.get(str(p),'?') for p in i['people'])}. Sources: {'; '.join(s['name']+(' <'+s['url']+'>' if s.get('url') else '') for s in i['sources'])}.")
w('\n## The book\n\n'+re.sub(r'^% \w+ \| ([^|]+)\| (.*)$',r'### PART: \1\n\n\2',open('src/book.md').read().replace('\n% end\n','\n').replace('\n# ','\n### '),flags=re.M))
w('\n## Documents and pictures we hold\n')
for d in json.load(open('data/documents.json')):
    w(f"- `{d['f']}` ({d['kind']}, {d['d'] or 'no date'}; {'picture of a place, not a relative' if d['g']=='The places' else 'people '+', '.join(d['p'])}): **{d['title']}**. {d['text']} Source: {d['src']} {'<'+d['url']+'>' if d['url'] else ''} {d['lic']}")
    for k,t in (('o','Original'),('e','English'),('u','Not sure')):
        if d[k]: w(f"  - {t}: "+re.sub(r'\s+',' ',d[k]))
w('\n## Branches of the Ancestry tree we do not accept\n')
for n,a,z,k,v,x in F['CL']['rows']: w(f'- {n} (we keep to generation {a}; the tree claims generation {z}; {k} extra people). {v}. {x}')
w('\n## Open questions\n')
for l in S.select('#help ol>li'): w(f"- **{tx(l.h3)}** {tx(l.p)}")
w('\n## Questions already answered\n')
for l in S.select('#solved li'): w('- '+tx(l))
R=[json.load(open(f)) for f in sorted(glob.glob('research/*.json'))]
who=lambda ids:', '.join(f"{i} {name.get(str(i),'(not in our tree now)')}" for i in ids)
w('\n## Research findings, with grades\n\nThese are research notes. The People and Stories sections above hold the version we checked and settled on. Where they differ, trust those.\n')
for r in R:
    for x in r.get('findings',[]): w(f"- [{x['grade']}] {who(x['person_ids'])}: {x['claim']} Conflicts: {x.get('conflicts') or 'none noted'} Source: {x['source']} <{x['url']}>")
w('\n## Likely mistakes in the Ancestry tree\n')
for r in R:
    for x in r.get('tree_errors',[]): w(f"- {who(x['person_ids'])}: {x['problem']} Evidence: {x['evidence']} Fix: {x['suggested_fix']}")
w('\n## Where to look next\n')
for r in R:
    for x in r.get('leads',[]): w('- '+x)
w("\n## Searched and not found\n\nThis saves repeating a search. It doesn't mean the record doesn't exist.\n")
for r in R:
    for x in r.get('not_found',[]): w('- '+x)
A=json.loads(re.search(r'=\s*(\{.*\})',open('site/atlas-data.js').read(),re.S)[1])
w('\n## Places\n\nLatitude and longitude are for the village or town centre unless noted.\n')
for q in A['places'].values(): w(f"- {q[0]}: {q[1]}, {q[2]}{'. '+q[3] if q[3] else ''}")
yr=lambda y:str(y) if not isinstance(y,list) else str(y[0]) if y[0]==y[1] else f'{y[0]} to {y[1]}'
w('\n## Houses and addresses\n')
for q in A['land']['spots']:
    if q['k']=='House': w(f"- {q['n']}, {yr(q['y'])}: {who(q['p'])}. {q['x']}")
for q in A['land']['lost']: w(f"- Not on the map: {q['n']}, {yr(q['y'])}: {who(q['p'])}. {q['x']}")
s='\n'.join(o)+'\n';assert not re.search(r'\b\d{3}-\d{2}-\d{4}\b',s)
open('FAMILY-HISTORY-FOR-LLM.md','w').write(s.replace('2. Same name is not same person.','2. Some people are ancestors twice, and are listed once. The second position points back: '+', '.join(f'{a} is {b} ({name[b]})' for a,b in F['SAME'].items())+'. Same name is not same person.',1));print('export',len(s)//1000,'KB,',len(P),'people')
