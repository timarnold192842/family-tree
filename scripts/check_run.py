"""Check the finds of a long run against the house rules:  python scripts/check_run.py research/runs/<folder>
It checks that the work was done and the grade is allowed. It can't tell whether a reading is right."""
import json,os,re,sys,unicodedata
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
LIMIT={'record':4,'print':3,'index':3,'tree':2}
norm=lambda s:' '.join(re.sub(r'[^\w ]',' ',unicodedata.normalize('NFKC',str(s)).casefold()).split())
def check(f):
    bad=[];need=lambda k:f.get(k) or bad.append(f'no {k}')
    if re.search(r'\b\d{3}-\d{2}-\d{4}\b',json.dumps(f)):bad.append('looks like a Social Security number')
    if 'not_found' in f:
        for k in('where','control'):need(k)
        if len(f.get('spellings') or [])<3:bad.append('fewer than three spellings tried')
        return bad
    for k in('person','claim','source','url','image','read1','read2','fields1','fields2','rival'):need(k)
    g,kind=f.get('grade'),f.get('kind')
    if kind not in LIMIT:bad.append('kind must be one of '+', '.join(LIMIT))
    if type(g) is not int or not 0<=g<=4:bad.append('grade must be 0 to 4');g=0
    if len(set(map(norm,f.get('matches') or [])))<2 and g>1:bad.append('needs two matching details besides the name')
    p=f.get('image') or ''
    if p:
        try:
            with Image.open(p) as i:
                i.load()
                if max(i.size)<800:bad.append(f'image is too small to read: {i.size[0]} by {i.size[1]}')
        except Exception as e:bad.append(f'image will not open: {p}')
    a,b=f.get('fields1') or {},f.get('fields2') or {}
    diff=[k for k in sorted(set(a)|set(b)) if norm(a.get(k,''))!=norm(b.get(k,''))]
    if diff and g>2:bad.append('the two readings differ on '+', '.join(diff)+', so possible at most')
    if g>LIMIT.get(kind,4) and not f.get('second_source'):bad.append(f'a single {kind} can be graded {LIMIT[kind]} at most')
    if g==4 and f.get('link') and not f.get('second_source'):
        w=norm(f.get('relation_words',''))
        if not w:bad.append('proven needs the words that state the relationship, or a second source')
        elif w not in norm(f.get('read1','')) or w not in norm(f.get('read2','')):bad.append('the relationship words are not in both readings')
    return bad
def main(d):
    n=fail=0;seen=set()
    for i,l in enumerate(open(os.path.join(d,'findings.jsonl'),encoding='utf-8'),1):
        if not l.strip():continue
        n+=1
        try:f=json.loads(l)
        except ValueError as e:print(f'FAIL line {i}: not JSON ({e})');fail+=1;continue
        bad=check(f);k=f.get('id')
        if not k or k in seen:bad.append('needs its own id')
        seen.add(k);fail+=bool(bad);print(('FAIL ' if bad else 'ok   ')+str(k)+(': '+'; '.join(bad) if bad else ''))
    print(f'{n-fail} of {n} passed');return 1 if fail else 0
if __name__=='__main__':sys.exit(main(sys.argv[1]))
