# Turn raw captures into the family map's own look. Output: static/sheets/*.webp + data/sheets.json
import json,sys,glob,os,shutil,math,numpy as np,cv2,cairocffi as cairo
sys.path.insert(0,os.path.dirname(__file__))
from sheets import SH,box,W,H
B="new-captures/"  # only used when a capture is missing from geo/raw
RAW={'r-europe-s':'hxuya4','r-europe-n':'8ep56g','r-lakes':'sbvbrj','r-ger-s':'13c882','r-ger-n':'c0tnz6','r-cornwall':'vupsqf','r-michigan':'2ydij6','r-pomerania':'htm0o2','r-atlantic':'81t9f1',
'franconia':'tndubh','schwaningen':'30dxnf','vogtland':'vsj68v','weida':'pcg3ar','thuringia':'10e9h0','schkoelen':'34pr80','berlin-c':'td3oi2','tempelhof':'ucw1v3','frankfurt':'k1htcc','bornheim':'y2dwgq','taunus':'oejqbq','cornwall':'5qbj8l','stdennis':'ldadi1',
'husby':'islb9o','middlesex':'fz0poz','baycounty':'irqcym','baycity':'xi4qgf','hamilton':'afowfw','columbus':'p2bccu','newyork':'vf6q67','erfurt':'8bfjqw','leuna':'nob4ws','berlin':'qvljn4','deutschkreutz':'9jm6h4','uckermark':'l9fm13','neustettin':'2o3y8r','briesen':'pbzxg5','hofstetten':'8mxtst','neuendettelsau':'21dvz0','menna':'dft76c','portland':'op3uz2','farm-street':'9va2rc'}
BX={k:box(k) for k in SH}
BX|={'r-atlantic':(-13972099,2106859,4843901,11828459),'hofstetten':(1192144,6332689,1202784,6338177),'neuendettelsau':(1195817,6320908,1206457,6326396),'menna':(-554220,6504737,-543580,6510225)}
for k,v in RAW.items():
    f='geo/raw/'+k+'.jpg'
    if not os.path.exists(f): shutil.copy(glob.glob(B+f'*{v}*')[0],f)
R=6378137;ME=lambda o,a:(math.radians(o)*R,math.log(math.tan(math.pi/4+math.radians(max(-84,min(84,a)))/2))*R)
G={}
def geo(n):
    if n not in G:
        out=[]
        for f in json.load(open(f'geo/{n}.json'))['features']:
            g=f['geometry']
            if not g: continue
            t=g['type'];c=g['coordinates'];L=[c] if t=='LineString' else c if t in('MultiLineString','Polygon') else [r for p in c for r in p]
            for ring in L:
                a=np.array([ME(*q[:2]) for q in ring]);out.append((a.min(0),a.max(0),a,f['properties']))
        G[n]=out
    return G[n]
def path(cx,n,b,s,flt=None):
    for lo,hi,a,p in geo(n):
        if hi[0]<b[0] or lo[0]>b[2] or hi[1]<b[1] or lo[1]>b[3] or (flt and not flt(p)): continue
        cx.move_to((a[0,0]-b[0])*s,(b[3]-a[0,1])*s)
        for x,y in a[1:]: cx.line_to((x-b[0])*s,(b[3]-y)*s)
def lerp(t,st):
    t=np.clip(t,0,1);xs=[s[0] for s in st];return np.stack([np.interp(t,xs,[int(s[1][i:i+2],16) for s in st]) for i in(1,3,5)],-1).astype(np.float32)
def feather(h,w,d):
    x=np.minimum(np.arange(w),np.arange(w)[::-1])/d;y=np.minimum(np.arange(h),np.arange(h)[::-1])/d
    a=np.clip(np.minimum(x[None],y[:,None]),0,1);return (a*a*(3-2*a)*255).astype(np.uint8)
meta={}
def relief(k):
    b=BX[k];im=cv2.imread(f'geo/raw/{k}.jpg');w,h=(3040,int(round(3040*(b[3]-b[1])/(b[2]-b[0]))))
    im=cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32);s=w/(b[2]-b[0])
    L=im@np.array([.114,.587,.299],np.float32);sg=w/55
    # hillshade is the fine structure of lightness, separate from the colour bands
    sh=L/(cv2.GaussianBlur(L,(0,0),14)+1);sh=np.clip(1+(cv2.GaussianBlur(sh,(0,0),1.1)-1)*1.15,.62,1.3)
    S=cv2.GaussianBlur(im,(0,0),9);warm=(S[...,2]-S[...,1])/60;dark=(200-S[...,1])/110
    land=lerp(np.clip(.25+warm*.55+np.maximum(0,dark)*.25*(warm>0),0,1),[(0,'#dfe0bb'),(.25,'#e9e2c2'),(.6,'#dcc79b'),(1,'#b99769')])
    deep=np.clip((235-(S[...,2]))/190,0,1)
    sea=lerp(deep,[(0,'#b9d6cd'),(.3,'#a3c9c2'),(.55,'#77aca9'),(.8,'#4d8a8b'),(1,'#2f6a6f')])
    m=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);cx=cairo.Context(m);cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);path(cx,'ne_10m_land',b,s);cx.set_source_rgba(1,1,1,1);cx.fill()
    cx.set_operator(cairo.OPERATOR_CLEAR)
    cx.set_fill_rule(cairo.FILL_RULE_WINDING);path(cx,'ne_10m_lakes',b,s);cx.fill()
    mk=np.frombuffer(m.get_data(),np.uint8).reshape(h,w,4)[...,3].astype(np.float32)[...,None]/255
    # soft halo of lighter water along the coast
    halo=cv2.GaussianBlur(mk[...,0],(0,0),16)[...,None]*(1-mk)
    sea=sea+(np.array([221,236,226],np.float32)-sea)*halo*.8
    shs=1+(sh-1)*.55
    o=(land*sh[...,None])*mk+(sea*shs[...,None])*(1-mk);o=np.clip(o,0,255).astype(np.uint8)
    buf=np.dstack([o[...,::-1],np.full((h,w),255,np.uint8)]).copy();sf=cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()),cairo.FORMAT_ARGB32,w,h,w*4);cx=cairo.Context(sf);cx.set_line_join(cairo.LINE_JOIN_ROUND);cx.set_line_cap(cairo.LINE_CAP_ROUND)
    mpp=(b[2]-b[0])/w;rk=4 if mpp>3000 else 7 if mpp>800 else 12
    for n in('ne_10m_rivers_lake_centerlines',)+(('ne_10m_rivers_europe',) if mpp<700 else ()):
        path(cx,n,b,s,lambda p:(p.get('scalerank') or 0)<=rk);cx.set_source_rgba(.36,.62,.64,.85);cx.set_line_width(2 if mpp>800 else 2.6);cx.stroke()
    path(cx,'ne_10m_land',b,s);cx.set_source_rgba(.18,.36,.36,.55);cx.set_line_width(1.5);cx.stroke()
    path(cx,'ne_10m_lakes',b,s);cx.set_source_rgba(.18,.36,.36,.4);cx.set_line_width(1.2);cx.stroke()
    cx.set_dash([10,7]);path(cx,'ne_10m_admin_0_boundary_lines_land',b,s);cx.set_source_rgba(.42,.24,.12,.6);cx.set_line_width(2.2);cx.stroke()
    if mpp<1800:
        cx.set_dash([3,6]);path(cx,'ne_10m_admin_1_states_provinces_lines',b,s,lambda p:p.get('adm0_a3') in('USA','CAN','DEU'));cx.set_source_rgba(.42,.24,.12,.5);cx.set_line_width(1.6);cx.stroke()
    o=np.frombuffer(sf.get_data(),np.uint8).reshape(h,w,4)[...,:3].copy()
    return o
def detail(k):
    im=cv2.imread(f'geo/raw/{k}.jpg').astype(np.float32);g=im.mean(-1,keepdims=True)
    sat=.72 if k not in('farm-air',) else .95;im=g+(im-g)*sat
    if k!='farm-air': im*=np.array([.90,.965,.99],np.float32)
    return np.clip(im,0,255).astype(np.uint8)
def save(k,o,d,q):
    if d: o=np.dstack([o,feather(*o.shape[:2],d)])
    cv2.imwrite(f'static/sheets/{k}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,q])
if __name__=='__main__':
    only=sys.argv[1:]
    if os.path.exists('data/sheets.json'): meta=json.load(open('data/sheets.json'))
    for f in sorted(glob.glob('geo/raw/*.jpg')):
        k=os.path.basename(f)[:-4]
        if only and k not in only: continue
        if k.startswith('r-'): save(k,relief(k),110 if k=='r-atlantic' else 160,76)
        else: save(k,detail(k),46,80)
        b=BX[k];meta[k]={'b':[round(v) for v in b],'u':round((b[2]-b[0])/1520,2),'kb':os.path.getsize(f'static/sheets/{k}.webp')//1024};print(k,meta[k])
    json.dump(meta,open('data/sheets.json','w'),indent=1)
