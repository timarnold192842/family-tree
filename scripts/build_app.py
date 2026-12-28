# Build the app's content (stories, documents, book, notes) into site/content.js, with thumbnails.
import json,os,re,glob,shutil
from bs4 import BeautifulSoup as BS
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
F=json.load(open('data/family.json'));S=BS(open('src/old/page.html').read(),'html.parser')
L=lambda p:json.load(open(p)) if os.path.exists(p) else []
for d in('site/documents','site/thumbs'):os.makedirs(d,exist_ok=True)
X=json.load(open('data/app.json'))  # hand-kept links: story -> picture, order, overrides
# ---- documents
docs=[];seen=set()
def add(e,src,group):
    f=e['file'];
    if f in X['skip'] or f in seen or not os.path.exists(src):return
    seen.add(f);e={**e,**X['doc'].get(f,{})};out='site/documents/'+f
    if os.path.abspath(src)!=os.path.abspath(out):
        im=Image.open(src).convert('RGB')
        if max(im.size)>2200:im.thumbnail((2200,2200),Image.LANCZOS)
        im.save(out,quality=84,progressive=True) if f.endswith('jpg') else im.save(out)
    im=Image.open(out);w,h=im.size;t='thumbs/'+re.sub(r'\.\w+$','.webp',f)
    if e.get('kind')=='Archive card' or ('capture/s' in src or 'capture/c' in src) and os.path.getsize(out)<150000:t='documents/'+f
    elif not os.path.exists('site/'+t) or os.path.getmtime('site/'+t)<os.path.getmtime(out):
        i=im.convert('RGB');i.thumbnail((900,560),Image.LANCZOS);i.save('site/'+t,quality=78)
    y=re.search(r'\d{4}',str(e.get('date','')));docs.append({'id':re.sub(r'\.\w+$','',f),'f':'documents/'+f,'t':t,'w':w,'h':h,'d':str(e.get('date','')),'y':int(y[0]) if y else 0,'title':e['title'],'kind':e.get('kind',''),'g':e.get('group',group),'text':e.get('text',''),'p':[str(p) for p in e.get('people',[]) if str(p) not in('1','2','3','k1','k3','h1','h2','h3')],'place':e.get('place',''),'src':e.get('source',''),'url':e.get('url',''),'lic':e.get('licence',''),'r':[[r['label'],r.get('note',''),*[round(float(r[k]),4) for k in 'xywh']] for r in e.get('regions') or []],'o':e.get('original',''),'e':e.get('english',''),'u':e.get('unsure','')})
for e in L('capture/marks/marks.json'):add(e,('capture/marks/' if e['file'].startswith('signature') else 'site/documents/')+e['file'],'Signatures' if e['file'].startswith('signature') else 'Records')
for e in L('capture/records/records.json'):add(e,'capture/records/'+e['file'],'Records')
for e in L('capture/period/period.json'):add(e,'capture/period/'+e['file'],'The places')
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower().encode('ascii','ignore').decode()).strip('-')[:60]
# ---- every source: a name and a saved picture
import hashlib
cid=lambda p:'c-'+hashlib.md5(os.path.basename(p).encode()).hexdigest()[:6]+'.jpg' if '/cards/' in p else os.path.basename(p)  # short names for cards in the app
SR={};U={};CV={}
def bare(u):return re.sub(r'#.*$','',u or '').rstrip('/')
SL=L('capture/sources/sources.json')
for e in SL:
    i=e.get('doc') or ''
    if not i or i not in {d['id'] for d in docs}:
        p='capture/sources/'+os.path.basename(e['file']) if e.get('file') else 'capture/sources/cards/source-'+slug(e['name'])+'.jpg'
        if not os.path.exists(p):print('NO PICTURE for source',e['key'],e['name']);continue
        n=cid(p);i=re.sub(r'\.\w+$','',n)
        add({'file':n,'date':e['date'] if e.get('title') else '','title':e.get('title') or e['name'],'kind':e.get('kindname') or ('Archive card' if '/cards/' in p else 'Saved copy'),'text':'' if '/cards/' in p else ' '.join(e.get('facts',[])),'people':e.get('people',[]),'source':', '.join(x for x in(e['name'],e.get('publisher',''),str(e.get('date',''))) if x),'url':e.get('url',''),'original':e.get('original',''),'english':e.get('english',''),'unsure':e.get('unsure','')},p,e.get('group','Sources'))
    SR[e['key']]=i
    for v in e.get('covers') or []:CV.setdefault(v.split(' (')[0]+(' husby' if '(Annes' in v else ''),[]).append(i)
    if e['key'].startswith('book:'):CV.setdefault(e['key'],[]).append(i)
    if e.get('url'):U[bare(e['url'])]=i
# ---- the history around them
CT=[]
for f in sorted(glob.glob('research/context-*.json')):
    for c in json.load(open(f))['items']:
        m=c.get('image') or {};i=''
        if m.get('file') and os.path.exists(m['file']):
            n=os.path.basename(m['file']);i=re.sub(r'\.\w+$','',n);add({'file':n,'date':m.get('date',''),'title':m.get('title') or c['title'],'kind':'Picture of the time','text':m.get('shows',''),'people':c['people'],'place':c['place'],'source':', '.join(x for x in(m.get('title',''),m.get('creator',''),m.get('date','')) if x),'url':m.get('url',''),'licence':m.get('licence','')},m['file'],'The places')
        ss=[]
        for s in c['sources']:
            p='capture/sources/cards/history-'+slug(s['name'])+'.jpg'
            if not os.path.exists(p):print('NO CARD for',s['name']);continue
            n=cid(p);add({'file':n,'date':'','title':s['name'],'kind':'Archive card','text':'','people':[],'source':', '.join(x for x in(s['name'],s.get('publisher',''),str(s.get('date',''))) if x),'url':s.get('url','')},p,'Sources');ss.append([s['name'],n[:-4]]);U.setdefault(bare(s.get('url','')),n[:-4])
        CT.append({'id':c['id'],'y':c['y'],'pl':c['place'],'t':c['title'],'x':c['text'],'w':c['touch'],'p':[str(p) for p in c['people']],'s':ss,'d':i})
CT.sort(key=lambda c:c['y'])
for d in docs:
    if d['url'] and d['g']!='Sources':U.setdefault(bare(d['url']),d['id'])
U.setdefault('https://ccel.org/ccel/watts/psalmshymns.II.102.html',SR.get('book:watts'))
def saved(h,k=None):  # after each link, a button that opens our own saved copy
    ids=[]
    for i in CV.get(k,[]):
        if i not in ids:ids.append(i)
    for u in re.findall(r'href="([^"]+)"',h):
        i=U.get(bare(u.replace('&amp;','&')))
        if i and i not in ids:ids.append(i)
    return h+(' <span class="svs">'+''.join(f'<button type="button" class="sv" data-d="{i}">Saved copy{"" if len(ids)==1 else " "+str(n+1)}</button>' for n,i in enumerate(ids))+'</span>' if ids else '')
docs.sort(key=lambda d:(d['y'],d['d']));names={str(p[0]):p for p in F['P']+F['KP']+F.get('HP',[])}
for d in docs:d['p']=[p for p in d['p'] if p in names]
# ---- stories
who={}
for k,v in F['ST'].items():
    for s in v:who.setdefault(str(s),[]).append(k)
def clean(e):
    for a in e.find_all('a',href=True):
        h=a['href']
        if h.startswith('#'):
            m=re.match(r'#docs?(\w+)',h);a.replace_with(a.get_text()) if 1 else 0
    return re.sub(r'\s+',' ',e.decode_contents()).strip()
stories=[]
# small family trees inside a story, for the ones with many names: data/story_trees.json
TREES=json.load(open('data/story_trees.json',encoding='utf-8'));assert not (set(TREES)-{a['id'][6:] for a in S.select('#stories article')}),'story_trees.json names a story we do not have'
def _tree(n):
    assert n.get('n') and not set(n)-set('n id w wid x q u k'.split()),n
    for f in('id','wid'):assert n.get(f) is None or n[f] in names,(n,'nobody has that id')
    for c in n.get('k',[]):_tree(c)
for t in TREES.values():
    for n in t['k']:_tree(n)
for a in S.select('#stories article'):
    i=a['id'].replace('story-','');s=X['story'].get(i,{})
    for f in a.select('figure'):f.extract()
    ps=[clean(p) for p in a.select('p')];ps=[re.sub(r'\s*<a[^>]*query=[^>]*>.*?</a>','',p) for p in ps];ps=[p for p in ps if not re.match(X['dropre'],p)]
    src=a.small and re.sub(r'(\s*[;,.]?\s*)(See (the|both|it|St|Wallen)[^.;]*?)(?=[.;]|$)','',clean(a.small)) or ''
    yr=int(re.search(r'\d{4}',i)[0]);stories.append({'id':i,'y':yr,'yl':a.b.get_text(),'title':s.get('title') or a.h3.get_text(),'ps':s.get('ps') or ps,'src':saved(src.strip(' .;')+'.') if src else '','p':[p for p in s.get('people',who.get(i,[])) if p in names],'docs':[x for x in s.get('docs',[]) if x in {d['id'] for d in docs}],'tour':s.get('tour'),'tree':TREES.get(i,{}).get('k')})
stories.sort(key=lambda s:s['y'])
# ---- the book
book=[];part=None;ids={d['id']:d for d in docs}
def inline(t):
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t);t=re.sub(r'\*(.+?)\*',r'<i>\1</i>',t)
    t=re.sub(r'\[\[([a-z]?\d+)\|(.+?)\]\]',r'<button type="button" class="pl" data-p="\1">\2</button>',t)
    return t
if os.path.exists('src/book.md'):
    notes={};ch=None;n=0
    raw=open('src/book.md').read()
    for m in re.finditer(r'^\[\^(\w+)\]: (.+)$',raw,re.M):notes[m[1]]=re.sub(r'\[(.+?)\]\((.+?)\)',r'<a href="\2">\1</a>',inline(m[2]))
    raw=re.sub(r'^\[\^\w+\]: .+$','',raw,flags=re.M);missing=[]
    for b in [x.strip() for x in re.split(r'\n\s*\n',raw) if x.strip()]:
        if b.startswith('# '):
            t,e=b[2:].split('|');ch={'t':t.strip(),'e':f'Chapter {len(book)+1} · '+e.strip(),'h':'','n':[]};book.append(ch)
            if part:ch['p']=part;part=None
            continue
        if b.startswith('% '):
            part=[x.strip() for x in b[2:].split('|')];part=part if len(part)==3 else ['end','',''];continue
        if ch is None:continue
        if b.startswith('!map '):
            ch['h']+=f'<figure class="map" data-map="{b[5:].split("|")[0].strip()}">'+open('src/maps/'+b[5:].split('|')[0].strip()+'.svg').read()+f'<figcaption>{inline(b.split("|")[1].strip())}</figcaption></figure>';continue
        if b.startswith('!'):
            i,r,c=(b[1:].split('|',2)+['',''])[:3];i=i.strip()
            if i not in ids:missing.append(i);continue
            d=ids[i];r=r.strip();g=next((q for q in d['r'] if q[0]==r),None) if r else None
            if r and not g:missing.append(i+' > '+r)
            im=Image.open('site/'+d['f']).convert('RGB');f=d['f']
            if g:
                W,H=im.size;q=im.crop((int(g[2]*W),int(g[3]*H),int(min(1,g[2]+g[4])*W),int(min(1,g[3]+g[5])*H)));f='thumbs/crop-'+re.sub(r'[^A-Za-z0-9]+','-',i+'-'+r).strip('-').lower()+'.jpg'
                small=q.width<560
                if q.width<900:q=q.resize((900,int(q.height*900/q.width)),Image.LANCZOS) if q.width>420 else q
                q.save('site/'+f,quality=86);im=q
            else:small=False;f=d['f'] if max(im.size)<1300 else d['t']
            ch['h']+=f'<figure class="{"small" if small else "wide" if im.width>im.height*1.7 else "tall" if im.height>im.width*1.15 else ""}"><button type="button" data-d="{i}"{f" data-r={chr(34)}{r}{chr(34)}" if g else ""}><img loading="lazy" width="{im.width}" height="{im.height}" src="{f}" alt="{d["title"]}"></button><figcaption>{inline(c.strip())}</figcaption></figure>';continue
        def fn(m):
            k=m[1]
            if k not in notes:missing.append('note '+k);return''
            ch['n'].append(saved(notes[k],'book:name husby' if k=='husby' else 'book:'+k));return f'<button type="button" class="fn" data-n="{len(ch["n"])-1}">{len(ch["n"])}</button>'
        ch['h']+='<p>'+re.sub(r'\[\^(\w+)\]',fn,inline(b.replace('\n',' ')))+'</p>'
    if missing:print('BOOK missing:',missing)
# ---- notes page
def sec(sel):
    e=S.select_one(sel);
    for a in e.select('a[href^="#"]'):a.unwrap()
    return e.decode_contents()
help_=[[l.h3.get_text(),clean(l.p)] for l in S.select('#help ol>li')];solved=[clean(l) for l in S.select('#solved li')]
srcs=[saved(clean(l),f'footer:{n+1}') for n,l in enumerate(S.select('footer li'))]
# Normal build: every image is its own file, no limit on how many.
# PACK=1 build: small images are bundled into site/cards/*.js, because a Claude artifact can hold only 512 files.
import base64,io
PACK=os.environ.get('PACK')=='1';full={d['id']:d['f'] for d in docs};small=[]
if not PACK:shutil.rmtree('site/cards',ignore_errors=True)
else:
    # cards travel in 16 small packs (a published page can hold 512 files), loaded when one is shown
    os.makedirs('site/cards',exist_ok=True);pk={h:{} for h in '0123456789abcdef'}
    for d in docs:
        m=re.match(r'c-([0-9a-f])[0-9a-f]{5}$',d['id'])
        if m:
            b=io.BytesIO();im=Image.open('site/'+d['f']).convert('RGB');im.thumbnail((1200,4000),Image.LANCZOS);im.save(b,'WEBP',quality=72);pk[m[1]][d['id']]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
            d['f']=d['t']="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='9' height='6'/%3E#"+d['id']
    for h,v in pk.items():open(f'site/cards/{h}.js','w').write('Object.assign(window.CARDS=window.CARDS||{},'+json.dumps(v)+');')
    for p in glob.glob('site/documents/c-??????.jpg'):os.remove(p)
    # so do thumbnails, about ten to a pack. data/thumb_packs.json remembers which pack each is in, so old packs don't change
    TP='data/thumb_packs.json';tp=json.load(open(TP)) if os.path.exists(TP) else {}
    tp={k:v for k,v in tp.items() if any(d['id']==k for d in docs)};cnt={}
    for v in tp.values():cnt[v]=cnt.get(v,0)+1
    tk={};sw={}
    for d in sorted((d for d in docs if d['t'].startswith('thumbs/')),key=lambda d:(d['g'],d['y'],d['id'])):
        if d['id'] not in tp:
            n=max(cnt or {0:0});n=n+1 if cnt.get(n,0)>=10 else n;tp[d['id']]=n;cnt[n]=cnt.get(n,0)+1
        n=tp[d['id']];im=Image.open('site/'+d['t']);w,h=im.size;i='t-%d-%s'%(n,hashlib.md5(d['id'].encode()).hexdigest()[:6])
        tk.setdefault(n,{})[i]='data:image/webp;base64,'+base64.b64encode(open('site/'+d['t'],'rb').read()).decode()
        q=f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'/%3E#{i}";sw[d['t']]=q;d['t']=q
    json.dump(tp,open(TP,'w'),indent=1)
    for p in glob.glob('site/cards/t*.js'):os.remove(p)
    for n,v in tk.items():open(f'site/cards/t{n}.js','w').write('Object.assign(window.CARDS=window.CARDS||{},'+json.dumps(dict(sorted(v.items())))+');')
    # and so do the smaller scans, six to a pack, byte for byte. data/doc_packs.json remembers which pack each is in
    DP='data/doc_packs.json';dp=json.load(open(DP)) if os.path.exists(DP) else {}
    full={d['id']:d['f'] for d in docs};small=[d for d in docs if d['f'].startswith('documents/') and os.path.getsize('site/'+d['f'])<=150000]
    dp={k:v for k,v in dp.items() if any(d['id']==k for d in small)};cnt={}
    for v in dp.values():cnt[v]=cnt.get(v,0)+1
    dk={}
    for d in sorted(small,key=lambda d:(d['g'],d['y'],d['id'])):
        if d['id'] not in dp:
            n=max(cnt or {0:0});n=n+1 if cnt.get(n,0)>=6 else n;dp[d['id']]=n;cnt[n]=cnt.get(n,0)+1
        n=dp[d['id']];p='site/'+d['f'];i='d-%d-%s'%(n,hashlib.md5(d['id'].encode()).hexdigest()[:6]);w,h=Image.open(p).size
        dk.setdefault(n,{})[i]='data:image/%s;base64,'%{'jpg':'jpeg'}.get(p.rsplit('.',1)[1],p.rsplit('.',1)[1])+base64.b64encode(open(p,'rb').read()).decode()
        d['f']=f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'/%3E#{i}"
    json.dump(dp,open(DP,'w'),indent=1)
    for p in glob.glob('site/cards/d[0-9]*.js'):os.remove(p)
    for n,v in dk.items():open(f'site/cards/d{n}.js','w').write('Object.assign(window.CARDS=window.CARDS||{},'+json.dumps(dict(sorted(v.items())))+');')
    for ch in book:
        for k,q in sw.items():ch['h']=ch['h'].replace(f'src="{k}"',f'src="{q}"')
C={'ctx':CT,'sr':SR,'docs':docs,'stories':stories,'book':book,'help':help_,'solved':solved,'sources':srcs,'photos':sorted(os.path.basename(p)[:-4] for p in glob.glob('site/photos/*.jpg'))}
s=json.dumps(C,ensure_ascii=False,separators=(',',':'));open('site/content.js','w').write('window.CONTENT=JSON.parse('+json.dumps(s,ensure_ascii=False).replace('</','<\\/').replace('\u2028','').replace('\u2029','')+');\n')
for d in small:
    if full[d['id']] not in s and full[d['id']] not in ''.join(open(p).read() for p in glob.glob('site/*.html')+glob.glob('site/*.js')):os.remove('site/'+full[d['id']])
json.dump([{**d,'f':full[d['id']]} for d in docs],open('data/documents.json','w'),ensure_ascii=False,indent=1)
print('app:',len(docs),'documents',len(stories),'stories',len(book),'chapters')
