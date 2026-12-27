# Pin the township pages of the 1896 and 1916 county atlases to the ground, and fetch today's air photos of the same farms.
# Output: static/maps/*.webp and data/oldmaps.json. Run again only if a sheet is added:  .venv/bin/python scripts/pin_maps.py
# How: find where the section lines cross on the page, match them to the government's section corners
# (research/land/sections.json, from the BLM survey service), and bend the page to fit.
import json,math,os,io,time,urllib.request
from PIL import Image,ImageChops,ImageOps,ImageDraw,ImageFilter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SEC=json.load(open('research/land/sections.json'));R=6378137
mx=lambda q:(math.radians(q[0])*R,math.log(math.tan(math.pi/4+math.radians(q[1])/2))*R)
ll=lambda x,y:[round(math.degrees(x/R),6),round(math.degrees(2*math.atan(math.exp(y/R))-math.pi/2),6)]
def num(c,r): return r*6+(6-c if r%2==0 else c+1)  # sections snake: 6..1, 7..12, ...
SH={ # record image, township, section lines across and down the page (first guess, in pixels), sections shown elsewhere on the page
'merritt-1896':('1896-map-merritt-township.jpg','MI190130N0060E0',[12,288,563,840,1117,1397,1672],[268,547,824,1101,1376,1652,1932],{}),
'merritt-1916':('1916-map-merritt-township.jpg','MI190130N0060E0',[42,325,612,905,1190,1481,1775],[257,547,833,1118,1406,1696,1985],{}),
'monitor-1916':('1916-map-monitor-township.jpg','MI190140N0040E0',[25,280,560,843,1121,1399,1679],[282,559,836,1110,1388,1665,1945],{30:('MI190140N0050E0',1679,1388,1957,1665)}),
'beaver-1916':('1916-map-beaver-township.jpg','MI190150N0030E0',[30,298,579,860,1140,1420,1706],[290,554,832,1113,1397,1680,1962],{}),
}
def solve(A,B):  # least squares by normal equations
    n=len(A[0]);M=[[sum(a[i]*a[j] for a in A) for j in range(n)]+[sum(a[i]*b for a,b in zip(A,B))] for i in range(n)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(M[r][i]));M[i],M[p]=M[p],M[i]
        for r in range(n):
            if r!=i:
                f=M[r][i]/M[i][i];M[r]=[x-f*y for x,y in zip(M[r],M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def snap(px,W,H,x,y,rad=11,arm=70):  # slide to the darkest crossing of lines near the guess
    def best(v,o,horiz):
        s=[]
        for d in range(-rad,rad+1):
            t=n=0
            for k in range(-arm,arm+1):
                if abs(k)<6: continue
                a,b=(o+k,v+d) if horiz else (v+d,o+k)
                if 0<=a<W and 0<=b<H: t+=255-px[a,b];n+=1
            s.append((t/max(n,1)-abs(d)*1.2,d))
        return v+max(s)[1]
    for _ in range(2): y=best(y,x,True);x=best(x,y,False)
    return x,y
meta={}
for name,(f,tw,xs,ys,extra) in SH.items():
    im=Image.open('capture/records/'+f).convert('L');W,H=im.size;px=im.load();pts={}
    for n,c in SEC[tw].items():
        r,q=[(r,q) for r in range(6) for q in range(6) if num(q,r)==int(n)][0]
        for (dx,dy),g in zip(((0,0),(1,0),(1,1),(0,1)),c):pts.setdefault((xs[q+dx],ys[r+dy]),[]).append(g)
    for n,(tt,x0,y0,x1,y1) in extra.items():
        for q,g in zip(((x0,y0),(x1,y0),(x1,y1),(x0,y1)),SEC[tt][str(n)]):pts.setdefault(q,[]).append(g)
    C=[]
    for (x,y),g in pts.items():
        if not(0<=x<W and 0<=y<H): continue
        C.append((mx([sum(v[0] for v in g)/len(g),sum(v[1] for v in g)/len(g)]),snap(px,W,H,x,y)))
    ox=sum(c[0][0] for c in C)/len(C);oy=sum(c[0][1] for c in C)/len(C);S=5000
    row=lambda x,y:(lambda u,v:[1,u,v,u*u,u*v,v*v])((x-ox)/S,(y-oy)/S)
    use=C
    for _ in range(4):
        A=[row(*m) for m,_ in use];fx=solve(A,[p[0] for _,p in use]);fy=solve(A,[p[1] for _,p in use])
        to=lambda x,y:(sum(a*b for a,b in zip(row(x,y),fx)),sum(a*b for a,b in zip(row(x,y),fy)))
        err=[math.dist(to(*m),p) for m,p in C];use=[c for c,e in zip(C,err) if e<9]
    mpp=1609.34/278;e=sorted(math.dist(to(*m),p)*mpp*3.281 for m,p in use)
    # the page, bent to fit
    rings=[[mx(q) for q in SEC[tw][n]] for n in SEC[tw]]+[[mx(q) for q in SEC[t[0]][str(n)]] for n,t in extra.items()]
    X=[q[0] for r in rings for q in r];Y=[q[1] for r in rings for q in r];x0,x1,y0,y1=min(X)-60,max(X)+60,min(Y)-60,max(Y)+60
    k=(1/math.cos(math.radians(43.6)))*1609.34/300;w,h=round((x1-x0)/k),round((y1-y0)/k);N=48;mesh=[]
    for i in range(0,w,N):
        for j in range(0,h,N):
            a,b=min(i+N,w),min(j+N,h);q=[]
            for u,v in((i,j),(i,b),(a,b),(a,j)):q+=to(x0+u*k,y1-v*k)
            mesh.append(((i,j,a,b),q))
    g=im.transform((w,h),Image.MESH,mesh,Image.BICUBIC,fillcolor=255);inside=Image.new('L',(W,H),255).transform((w,h),Image.MESH,mesh,Image.NEAREST,fillcolor=0)
    mask=Image.new('L',(w,h),0);d=ImageDraw.Draw(mask)
    for r in rings:d.polygon([((x-x0)/k,(y1-y)/k) for x,y in r],fill=255)
    mask=mask.filter(ImageFilter.MaxFilter(9));mask=Image.composite(mask,Image.new('L',(w,h),0),inside)
    c=ImageOps.colorize(g,'#2b2118','#f6ecd3',blackpoint=20,whitepoint=235);c.putalpha(mask);c.save(f'static/maps/{name}.webp',quality=72,method=6)
    meta[name]={'c':[ll(x0,y1),ll(x1,y1),ll(x1,y0),ll(x0,y0)],'fit':round(sum(e)/len(e)),'corners':len(use)}
    print(name,f'{len(use)} of {len(C)} corners, middle miss {e[len(e)//2]:.0f} ft, worst {e[-1]:.0f} ft',(w,h),os.path.getsize(f'static/maps/{name}.webp')//1024,'KB')
# ---- today, from the air (USGS, public domain): the ground around each group of farms
AIR={'air-grigg':('MI190130N0060E0',[3,2]),'air-kleinert':('MI190130N0060E0',[17]),'air-arndt':('MI190130N0060E0',[34]),'air-draves':('MI190150N0030E0',[20,21,28]),'air-arnold':('MI190140N0050E0',[19,30])}
for name,(tw,ns) in AIR.items():
    q=[mx(c) for n in ns for c in SEC[tw][str(n)]];x0,x1,y0,y1=min(a for a,_ in q)-150,max(a for a,_ in q)+150,min(b for _,b in q)-150,max(b for _,b in q)+150
    if name=='air-arnold': y1=(y0+y1)/2+900
    s=min(1600/(x1-x0),1600/(y1-y0));w,h=round((x1-x0)*s),round((y1-y0)*s);o=f'static/maps/{name}.webp'
    if not os.path.exists(o):
        u=f'https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPPlus/ImageServer/exportImage?bbox={x0},{y0},{x1},{y1}&bboxSR=3857&imageSR=3857&size={w},{h}&f=image&format=jpg'
        for n in range(6):  # the server is slow and often times out
            try:Image.open(io.BytesIO(urllib.request.urlopen(u,timeout=120).read())).convert('RGB').save(o,quality=74,method=6);break
            except Exception as e:print('  again:',e);time.sleep(8)
        else:print('  NO PICTURE',name);continue
    meta[name]={'c':[ll(x0,y1),ll(x1,y1),ll(x1,y0),ll(x0,y0)]};print(name,(w,h),os.path.getsize(o)//1024,'KB')
# ---- the mills: air photo and old 1:25,000 survey sheet, already lined up by the Saxon survey office (GeoSN, dl-de/by-2-0)
MILL={'zebaoth':(11.9869,50.5906),'wallen':(11.9843,50.5984)};GEO='https://geodienste.sachsen.de/'
for name,c in MILL.items():
    x,y=mx(c);r=900
    for kind,lay in (('air','wms_geosn_dop-rgb/guest?LAYERS=sn_dop_020'),('survey','wms_geosn_hist/guest?LAYERS=messtischblatt_vor_1945')):
        n=f'{kind}-{name}';o=f'static/maps/{n}.webp'
        if not os.path.exists(o):
            u=f'{GEO}{lay}&SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&STYLES=&CRS=EPSG:3857&BBOX={x-r},{y-r},{x+r},{y+r}&WIDTH=1600&HEIGHT=1600&FORMAT=image/png'
            im=Image.open(io.BytesIO(urllib.request.urlopen(u,timeout=120).read())).convert('RGB')
            if kind=='survey':im=ImageChops.multiply(im,Image.new('RGB',im.size,'#f6ecd3'))
            im.save(o,quality=74,method=6)
        meta[n]={'c':[ll(x-r,y+r),ll(x+r,y+r),ll(x+r,y-r),ll(x-r,y-r)]};print(n,os.path.getsize(o)//1024,'KB')
json.dump(meta,open('data/oldmaps.json','w'),indent=1)
