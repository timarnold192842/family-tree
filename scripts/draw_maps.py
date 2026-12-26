# Drawn maps for the book, from Natural Earth outlines (public domain). Output: src/maps/*.svg
import json,math,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
G={}
def geo(n):
    if n not in G:
        o=[]
        for f in json.load(open(f'geo/{n}.json'))['features']:
            g=f['geometry']
            if not g:continue
            c=g['coordinates'];t=g['type'];L=[c] if t=='LineString' else c if t in('MultiLineString','Polygon') else [r for p in c for r in p]
            o+=[[q[:2] for q in r] for r in L]
        G[n]=o
    return G[n]
INK='#24433a';SEA='#5d8d92';RED='#b23a24'
def make(name,box,W,H,places,routes=(),sea=(),scale=None,extra='',rivers=('ne_10m_rivers_lake_centerlines','ne_10m_rivers_europe'),land='ne_10m_land',lakes=True,states=False,borders=True,mind=1.1,areas=(),compass=None):
    x0,y0,x1,y1=box;k=math.cos(math.radians((y0+y1)/2));s=min(W/((x1-x0)*k),H/(y1-y0));ox=(W-(x1-x0)*k*s)/2;oy=(H-(y1-y0)*s)/2
    P=lambda lo,la:((lo-x0)*k*s+ox,(y1-la)*s+oy)
    def path(rings,close=False):
        d=[]
        for r in rings:
            la=[p[1] for p in r];lo=[p[0] for p in r];m=(x1-x0)*.15
            if max(lo)<x0-m or min(lo)>x1+m or max(la)<y0-m or min(la)>y1+m:continue
            q=[];pen=False;last=None
            for p in r:
                X,Y=P(*p);near=-40<X<W+40 and -40<Y<H+40
                if not near:pen=False;last=None;continue
                if last and math.hypot(X-last[0],Y-last[1])<mind:continue
                q.append(('L' if pen else 'M')+f'{X:.1f} {Y:.1f}');pen=True;last=(X,Y)
            if len(q)>1:d.append(''.join(q))
        return ''.join(d)
    c=f'c-{name}';o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Drawn map" xmlns="http://www.w3.org/2000/svg" style="stroke-linecap:round;stroke-linejoin:round"><clipPath id="{c}"><rect width="{W}" height="{H}"/></clipPath><mask id="m-{name}"><radialGradient id="g-{name}" r=".72"><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient><rect width="{W}" height="{H}" fill="url(#g-{name})"/></mask><g clip-path="url(#{c})" mask="url(#m-{name})" fill="none">']
    coast=path(geo(land));lk=path(geo('ne_10m_lakes')) if lakes else ''
    for w,op in((13,.16),(8,.28),(3.6,.5)):o.append(f'<path d="{coast}{lk}" stroke="{SEA}" stroke-width="{w}" stroke-opacity="{op}"/>')
    o.append(f'<path d="{coast}{lk}" stroke="{INK}" stroke-width="1.5"/>')
    rv=''.join(path(geo(r)) for r in rivers);o.append(f'<path d="{rv}" stroke="{SEA}" stroke-width="3.2"/><path d="{rv}" stroke="#fbfcf8" stroke-width="1.1"/>')
    if borders:o.append(f'<path d="{path(geo("ne_10m_admin_0_boundary_lines_land"))}" stroke="{INK}" stroke-opacity=".6" stroke-width="1.3" stroke-dasharray="9 4 1.500 4"/>')
    if states:o.append(f'<path d="{path(geo("ne_10m_admin_1_states_provinces_lines"))}" stroke="{INK}" stroke-opacity=".4" stroke-width="1" stroke-dasharray="4 4"/>')
    o.append('</g>');F='font-family:\'Libre Caslon Text\',Georgia,serif'
    for r in routes:
        pts=[P(*q) for q in r['pts']];d=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
        for a,b in zip(pts,pts[1:]):
            L=math.hypot(b[0]-a[0],b[1]-a[1]);bend=r.get('bend',.12);d+=f'Q{(a[0]+b[0])/2+(b[1]-a[1])*bend:.1f} {(a[1]+b[1])/2-(b[0]-a[0])*bend:.1f} {b[0]:.1f} {b[1]:.1f}'
        o.append(f'<path d="{d}" fill="none" stroke="#fbfcf8" stroke-width="6"/><path d="{d}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="{r.get("dash","8 6")}"/>')
    for t,lo,la,z in sea:X,Y=P(lo,la);o.append(f'<text x="{X:.0f}" y="{Y:.0f}" text-anchor="middle" style="{F};font-style:italic;font-size:{z}px;fill:{SEA};letter-spacing:.04em">{t}</text>')
    for t,lo,la,z in areas:X,Y=P(lo,la);o.append(f'<text x="{X:.0f}" y="{Y:.0f}" text-anchor="middle" style="{F};font-size:{z}px;fill:{INK};letter-spacing:.2em;opacity:.75">{t}</text>')
    for t,lo,la,pos,main in places:
        X,Y=P(lo,la);dx,an={'r':(12,'start'),'l':(-12,'end'),'t':(0,'middle'),'b':(0,'middle')}[pos];dy={'r':6,'l':6,'t':-13,'b':25}[pos];z=20 if main else 16
        o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{6.500 if main else 3.600}" fill="{RED if main else "#fbfcf8"}" stroke="{INK if not main else "#fbfcf8"}" stroke-width="{2 if main else 1.500}"/>'+(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="8.500" fill="none" stroke="{INK}" stroke-width="1.200"/>' if main else '')+f'<text x="{X+dx:.1f}" y="{Y+dy:.1f}" text-anchor="{an}" style="{F};font-size:{z}px;fill:{INK};paint-order:stroke;stroke:#fbfcf8;stroke-width:5px">{t}</text>')
    if scale:
        mi,sx,sy=scale;L=mi/69.05*s;o.append(f'<g transform="translate({sx} {sy})" stroke="{INK}" stroke-width="1.500" fill="none"><path d="M0-5V5M0 0H{L:.1f}M{L:.1f}-5V5M{L/2:.1f}-3V3"/></g><text x="{sx+L/2:.0f}" y="{sy-12}" text-anchor="middle" style="{F};font-style:italic;font-size:16px;fill:{INK}">{mi} miles</text>')
    if compass:
        cx,cy=compass;o.append(f'<g transform="translate({cx} {cy})" stroke="{INK}" fill="none" stroke-width="1.200"><circle r="17"/><circle r="13" stroke-opacity=".5"/>'+''.join(f'<path transform="rotate({a})" d="M0-25 4-4 0 0Z" fill="{INK}"/><path transform="rotate({a})" d="M0-25-4-4 0 0Z" fill="#fbfcf8"/>' for a in(0,90,180,270))+f'</g><text x="{cx}" y="{cy-32}" text-anchor="middle" style="{F};font-size:17px;fill:{INK}">N</text>')
    o.append(extra+'</svg>');t=''.join(o);import re;t=re.sub(r'(\d\.\d)00\b',r'\1',t);open(f'src/maps/{name}.svg','w').write(t);print(name,len(t)//1000,'KB')
SHIP=lambda x,y,z=1:f'<g transform="translate({x} {y}) scale({z})" fill="#fbfcf8" stroke="{INK}" stroke-width="1.600" stroke-linejoin="round" stroke-linecap="round"><path d="M-46 14c10 3 80 3 94-2-4 12-9 18-16 20h-62c-8-3-13-9-16-18Z" fill="{INK}"/><path d="M-26 14V-44M4 14V-54M32 12V-38M48 12 68 2" fill="none"/><path d="M-39-34q13 6 26 0l3 18q-16 7-32 0ZM-43-13q17 7 34 0l2 18q-19 6-38 0ZM-9-45q13 6 26 0l4 22q-17 7-34 0ZM-13-20q17 7 34 0l2 24q-19 6-38 0ZM21-32q12 5 23 0l3 17q-14 6-29 0ZM18-12q15 6 30 0l1 17q-16 5-32 0Z"/><path d="M50 9 66-2 50-20Z"/><path d="M-70 38q9-6 18 0t18 0 18 0 18 0 18 0 18 0 18 0" fill="none" stroke="{SEA}"/></g>'
STEAM=lambda x,y,z=1:f'<g transform="translate({x} {y}) scale({z})" fill="#fbfcf8" stroke="{INK}" stroke-width="1.600" stroke-linejoin="round" stroke-linecap="round"><path d="M-64 6H70L58 26H-54Z" fill="{INK}"/><path d="M-42 6v-9h84v9M-32-3v-8h62v8"/><path d="M-10-11v-24h12v24M14-11v-24h12v24" fill="{RED}"/><path d="M-50 6V-40M52 6V-40" fill="none"/><path d="M-4-40q-10-12-26-8M20-40q-10-12-24-9" fill="none" stroke-opacity=".5"/><path d="M-80 32q10-6 20 0t20 0 20 0 20 0 20 0 20 0 20 0" fill="none" stroke="{SEA}"/></g>'
MILL=lambda x,y,z=1:f'<g transform="translate({x} {y}) scale({z})" fill="#fbfcf8" stroke="{INK}" stroke-width="1.600" stroke-linejoin="round" stroke-linecap="round"><path d="M-34 24V-8H26V24Z"/><path d="M-42-6-4-36 34-6Z" fill="{INK}"/><path d="M-24 24V6h12v18M-2 2h9v9h-9zM14 2h7v9h-7z"/><circle cx="40" cy="12" r="19"/><circle cx="40" cy="12" r="4" fill="{INK}"/><path d="M40-7v38M21 12h38M27-1l26 26M53-1 27 25"/><path d="M-60 32q9-5 18 0t18 0 18 0 18 0 18 0 18 0 18 0" fill="none" stroke="{SEA}"/></g>'
TREES=lambda q:''.join(f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="1.200" fill="#fbfcf8" stroke-linejoin="round"><path d="M0 9V2M-6 3 0-12 6 3Z"/><path d="M13 9V3"/><circle cx="13" cy="-2" r="5.500"/></g>' for x,y in q)
if __name__=='__main__':
    make('crossing',(-90,35,16,60),1000,430,[('Harburg',9.98,53.46,'b',1),('New York',-74.0,40.7,'b',1),('Bay City',-83.9,43.6,'t',1)],[{'pts':[(9.98,53.46),(-3,58.9),(-74,40.7)],'bend':.1},{'pts':[(-74,40.7),(-83.9,43.6)],'bend':-.2,'dash':'2 6'}],[('Atlantic Ocean',-42,43.5,27),('North Sea',3.2,56.2,14)],extra=SHIP(470,178,.95),land='ne_50m_land',rivers=(),lakes=False,compass=(560,370),mind=2.4)
    make('franconia',(10.25,48.95,11.35,49.62),1000,600,[('Höfstetten',10.7533,49.3601,'l',1),('Neuendettelsau',10.7887,49.2851,'r',1),('Unterschwaningen',10.6195,49.0808,'r',1),('Nuremberg',11.08,49.45,'r',0),('Ansbach',10.572,49.303,'l',0),('Bad Windsheim',10.415,49.502,'r',0)],scale=(10,70,556),compass=(925,520),borders=False,extra=TREES([(560,120),(610,142),(760,420),(815,440),(240,300),(200,325),(420,520),(660,60),(900,250)]))
    make('cornwall',(-5.25,50.05,-4.0,50.62),1000,620,[('St Dennis',-4.8832,50.3873,'r',1),('St Columb Major',-4.942,50.432,'t',1),('St Stephen',-4.8885,50.3428,'r',1),('Truro',-5.051,50.263,'l',0),('Plymouth',-4.142,50.371,'l',0),('Bodmin',-4.718,50.466,'r',0)],sea=[('Celtic Sea',-5.08,50.56,23),('English Channel',-4.45,50.13,23)],scale=(10,560,590),compass=(925,540),borders=False,extra=TREES([(560,130),(600,160),(690,250),(620,110)]))
    make('baycounty',(-84.35,43.36,-83.35,43.86),1000,660,[('Bay City',-83.889,43.594,'r',1),('Monitor',-83.97,43.606,'l',1),('Frankenlust',-83.9427,43.553,'l',1),('Merritt',-83.756,43.525,'r',1),('Beaver',-84.107,43.696,'l',1),('Saginaw',-83.951,43.419,'l',0)],sea=[('Saginaw Bay',-83.6,43.76,27)],scale=(5,70,625),compass=(925,570),borders=False,extra=TREES([(120,330),(170,350),(230,470),(200,100),(150,125),(330,560),(800,560),(850,590),(700,600)]))
    make('brazil',(-101,-35,-21,45),880,860,[('Belton, Texas',-97.46,31.06,'r',1),('New York',-74.0,40.7,'r',0),('Salvador',-38.5,-12.98,'r',1),('Rio de Janeiro',-43.17,-22.91,'r',1),('S\u00e3o Paulo',-46.63,-23.55,'l',1),('Porto Alegre',-51.22,-30.03,'l',1)],[{'pts':[(-97.46,31.06),(-74.0,40.7)],'bend':-.12,'dash':'2 6'},{'pts':[(-74.0,40.7),(-50,14),(-43.17,-22.91)],'bend':.07},{'pts':[(-43.17,-22.91),(-38.5,-12.98)],'bend':.12,'dash':'3 6'},{'pts':[(-43.17,-22.91),(-46.63,-23.55),(-51.22,-30.03)],'bend':.12,'dash':'3 6'}],[('Atlantic Ocean',-30,18,30)],areas=[('Brazil',-57,-9,26)],extra=SHIP(712,418,1),land='ne_50m_land',rivers=('ne_10m_rivers_lake_centerlines',),lakes=False,compass=(790,790),mind=2.4,scale=(500,70,820))
    make('wilhelm',(5.6,50.4,14.1,54.7),1000,800,[('Erfurt',11.0265,50.9871,'l',1),('Göhlitzsch',12.0341,51.3223,'r',1),('Bremen',8.8017,53.0793,'r',1),('Berlin',13.3889,52.517,'r',0),('Teltow',13.2706,52.402,'l',0),('Hamburg',9.966,53.546,'r',0)],[{'pts':[(11.0265,50.9871),(12.0341,51.3223),(8.8017,53.0793)],'bend':.1},{'pts':[(8.8017,53.0793),(7.9,54.35)],'bend':.05}],sea=[('North Sea',7.0,54.5,24)],scale=(50,60,765),compass=(930,700),mind=2.6,extra=STEAM(140,95,.9)+TREES([(330,560),(290,585),(420,640),(720,660),(560,400),(820,500)]))
