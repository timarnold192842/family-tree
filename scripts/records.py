"""Helpers for adding records and sources. Copy docs/example-update.py, change it, run it from the project folder.

    from records import *          (with sys.path including scripts/)
F, R, S, L are data/family.json, capture/records/records.json, capture/sources/sources.json, data/lives_extra.json.
Nothing is written until save().
"""
import json,os,unicodedata,datetime
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
_T=datetime.date.today();TODAY=f'{_T:%B} {_T.day}, {_T.year}'
FAMILYSEARCH='Public record. Digital image from FamilySearch, supplied by the family.'
FAMILY='Family papers. Photographed by the family.'
def _j(p):
    raw=open(p,encoding='utf-8').read()
    return json.loads(raw),(lambda o:open(p,'w',encoding='utf-8').write(json.dumps(o,ensure_ascii=False,indent=None if raw[:300].count('\n')<2 else 1)))
F,_wf=_j('data/family.json');R,_wr=_j('capture/records/records.json');S,_ws=_j('capture/sources/sources.json');L,_wl=_j('data/lives_extra.json')
def save():_wf(F);_wr(R);_ws(S);_wl(L)
def free_keys(n=8):
    "Source keys nobody uses yet. A key is one character."
    return [chr(c) for c in range(0x1401,0x1676) if chr(c) not in F['Q'] and unicodedata.category(chr(c))=='Lo'][:n]
def box(w,h,x0,y0,x1,y1):
    "Pixels in a w by h view of an image, as fractions of the image."
    return (x0/w,y0/h,x1/w,y1/h)
def _image(name,parts,regions,W):
    ims=[];off=[];y=0
    for f,x0,y0,x1,y1 in parts:
        i=Image.open(f).convert('RGB');w,h=i.size;c=i.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)));c=c.resize((W,int(c.height*W/c.width)),Image.LANCZOS);ims.append(c);off.append(y);y+=c.height+14
    H=y-14;o=Image.new('RGB',(W,H),'white')
    for c,q in zip(ims,off):o.paste(c,(0,q))
    o.save(f'capture/records/{name}.jpg',quality=84);out=[]
    for label,note,k,x0,y0,x1,y1 in regions:
        _,a,b,c,d=parts[k];h=ims[k].height
        out.append(dict(label=label,note=note,x=round((x0-a)/(c-a),4),y=round((off[k]+(y0-b)/(d-b)*h)/H,4),w=round((x1-x0)/(c-a),4),h=round((y1-y0)/(d-b)*h/H,4)))
    return out
def record(key,id,date,title,kind,text,people,place,source,url,parts,regions=(),unsure='',original='',english='',width=1900,licence=FAMILYSEARCH,publisher='FamilySearch'):
    """A record we hold a picture of. id is also the file name, like 1903-09-17-death-stefan-boehm.
    parts   = [(image path, x0,y0,x1,y1)]  pieces to crop and stack, as fractions of the image
    regions = [(label, note, part number, x0,y0,x1,y1)]  boxes to highlight, as fractions of the WHOLE source image"""
    assert key not in F['Q'],'that source key is taken: use free_keys()'
    r=_image(id,list(parts),regions,width)
    R.append(dict(file=id+'.jpg',date=date,title=title,kind=kind,text=text,people=people,place=place,source=source,url=url,licence=licence,regions=r,original=original,english=english,unsure=unsure))
    S.append(dict(key=key,name=source,kind='record',publisher=publisher,date=date,viewed=TODAY,doc=id,file='',card=False,facts=[],people=people,url=url,note='',covers=[]));F['Q'][key]=[source,url]
def card(key,name,publisher,date,url,facts,people):
    "A source we can't show a picture of. The build draws a card from the facts, written in our own words."
    assert key not in F['Q'],'that source key is taken: use free_keys()'
    F['Q'][key]=[name,url];S.append(dict(key=key,name=name,kind='source',publisher=publisher,date=date,viewed=TODAY,doc='',file='',card=True,facts=facts,people=people,url=url,note='',covers=[]))
def person(id,short,full,dates,note,level,sources,grade,why,settle='',born='',work=''):
    """Add or replace a person. level 1 to 3 is how well documented the person is.
    grade is the link to their CHILD: 4 proven, 3 probable, 2 possible, 1 unresolved, 0 disproven. Everyone needs why; below 4 needs settle."""
    id=str(id);side='KP' if id[0]=='k' else 'HP' if id[0]=='h' else 'P';num=id if side!='P' else int(id)
    F[side]=[x for x in F[side] if str(x[0])!=id]+[[num,short,full,dates,note,1]];F[side].sort(key=lambda x:int(str(x[0]).lstrip('khsr')))
    for c in sources:assert c in F['Q'],f'no source {c}'
    F['E'][id]=[level,sources];F['GR'][id]=[grade,why,settle];t=F['TR'].setdefault(id,{})
    if born:t['b']=born
    if work:t['w']=work
def life(id,*events,born=0,died=0):
    "Dots on the map: (year, place code, word). Place codes are the GZ list in scripts/build_map.py."
    x={'only':[list(e) for e in events]}
    if born:x['b']=born
    if died:x['d']=died
    L[str(id)]=x
def edit(path,*pairs):
    "Exact replacements in a text file. Each old text must be there exactly once."
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,a[:60],s.count(a));s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
