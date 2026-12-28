# people + tree facts + research -> site/atlas-data.js
import json,re,glob,os,math,sys,datetime
R=6378137
def ll(x,y): return round(math.degrees(2*math.atan(math.exp(y/R))-math.pi/2),5),round(math.degrees(x/R),5)
FM=json.load(open('data/family.json'));P={str(p[0]):{'name':p[2],'dates':p[3]} for p in FM['P']+FM['KP']+FM.get('HP',[])};T=json.load(open('data/tree_facts.json'))
# id: name, lat, lon, note, pattern in the tree's place text (first match wins, order matters)
GZ=[('rouen','Rouen, France',49.4431,1.0993,'','$^'),
('hague','The Hague, Netherlands',52.0775,4.3080,'','$^'),
('dammersbach','Dammersbach, near Hünfeld',50.6560,9.7440,'The marker is approximate.','$^'),
('steinhaus','Steinhaus, near Fulda',50.5870,9.7510,'The marker is approximate.','$^'),
('kolomea','Kolomea, Galicia',48.5306,25.0403,'Now Kolomyia, Ukraine.','$^'),
('landestreu','Landestreu, Galicia',49.0220,24.3730,'Now Zelenyi Yar, Ukraine. The marker is on Kalush, the nearest town.','$^'),
('weisenheim','Weisenheim am Berg, Germany',49.5107,8.1547,'','$^'),
('herxheim','Herxheim am Berg, Germany',49.5086,8.1797,'','$^'),
('chicago99','West 99th Street, Chicago',41.7146,-87.6683,'','$^'),
('champaign','Champaign, Illinois',40.1164,-88.2434,'','$^'),
('cylon','Cylon and Emerald, Wisconsin',45.1672,-92.3464,'Neighboring towns in St. Croix County. The marker is on Cylon.','$^'),
('riverfalls','River Falls, Wisconsin',44.8614,-92.6238,'','$^'),
('neely','Neely, Mississippi',31.1628,-88.7555,'The place Jimmye Hillman calls Old Washington.','$^'),
('wilkesgax','Wilkes County, Georgia',33.7368,-82.7393,'Our records give only the county. The marker is on Washington, the county seat.','$^'),
('elbertgax','Elbert County, Georgia',34.1110,-82.8671,'Our records give only the county. The marker is on Elberton, the county seat.','$^'),
('wilcoxal','Wilcox County, Alabama',31.9910,-87.2906,'Our records give only the county. The marker is on Camden, the county seat.','$^'),
('lexsc','Hollow Creek, Lexington District, South Carolina',33.9815,-81.2362,'The marker is on Lexington.','$^'),
('jasperms','Jasper County, Mississippi',32.0318,-89.0337,'Our records give only the county. The marker is on Paulding, where the mail came.','$^'),
('kaufmantx','Kaufman County, Texas',32.5890,-96.3089,'Our records give only the county. The marker is on Kaufman, the county seat.','$^'),
('coosa','Coosa County, Alabama',32.8890,-86.2194,'Our records give only the county. The marker is on Rockford, the county seat.','$^'),
('autauga','Autauga County, Alabama',32.4640,-86.4597,'Our records give only the county. The marker is on Prattville, the county seat.','$^'),
('smithms','Smith County, Mississippi',32.0335,-89.5223,'Our records give only the county. The marker is on Raleigh, the county seat.','$^'),
('itawamba','Guntown, Mississippi',34.4432,-88.6600,'This was Itawamba County until 1866 and Lee County after that.','$^'),
('elmo','Elmo, Texas',32.7229,-96.1644,'','$^'),('devine','Devine, Texas',29.1402,-98.9053,'','$^'),
('lauderdaleal','Lauderdale County, Alabama',34.7998,-87.6773,'Our records give only the county. The marker is on Florence, the county seat.','$^'),
('montauban','Montauban, France',44.0181,1.3550,'',r'Montauban'),
('kingwilliam','King William Parish, Virginia',37.5465,-77.9044,'',r'King William Parish'),
('louisville','Louisville, Kentucky',38.2527,-85.7585,'',r'Louisville'),
('menna','Menna, Cornwall',50.3547,-4.9315,'',r'Menna'),
('stdennis','St Dennis, Cornwall',50.3873,-4.8832,'',r'St\.? ?Dennis|Saint Dennis'),
('ststephen','St Stephen-in-Brannel, Cornwall',50.3428,-4.8885,'',r'St\.? ?Stephens?.?(?!By)|Saint Stephen|Brannel'),
('stcolumb','St Columb, Cornwall',50.4320,-4.9420,'',r'St\.? ?columb'),
('ludgvan','Ludgvan, Cornwall',50.1455,-5.4940,'',r'Ludgvan'),('stenoder','St Enoder, Cornwall',50.3687,-4.9560,'',r'St Enoder'),('stjust','St Just, Cornwall',50.1245,-5.6790,'',r'St Just'),
('merritt','Merritt Township, Michigan',43.5290,-83.7560,'',r'Merrit|Munger'),('beaver','Beaver Township, Michigan',43.6960,-84.1070,'',r'Beaver'),
('monitor','Monitor Township, Michigan',43.5935,-83.9270,'',r'Monitor'),('bangor','Bangor Township, Michigan',43.6360,-83.9080,'',r'Bange?or?r?,'),
('frankenlust','Frankenlust, Michigan',43.5632,-83.9427,'',r'Frankenlust|Kochville'),
('westbay','West Bay City, Michigan',43.6000,-83.8960,'',r'West Bay City|Wenona'),('baycity','Bay City, Michigan',43.5945,-83.8889,'',r'Bay City|^Bay, Michigan|^Bay County'),
('midland','Midland, Michigan',43.6156,-84.2472,'',r'Midland|^Larkin'),('saginaw','Saginaw County, Michigan',43.4195,-83.9508,'',r'Saginaw|Freeland'),('reese','Reese, Michigan',43.4506,-83.6961,'',r'Reese'),
('delaware','Delaware, Ontario',42.9130,-81.4150,'',r'Delaware(?! County)'),('caradoc','Caradoc, Ontario',42.8850,-81.5200,'',r'Caradoc|Middlesex (County|West)|Ekfrid'),
('neuendettelsau','Neuendettelsau, Bavaria',49.2851,10.7887,'',r'Neuendettelsau'),('ketteldorf','Ketteldorf, Bavaria',49.3519,10.7617,'',r'[KE]att?eldorf|Ketteldorf|Frankendorf'),
('hofstetten','Höfstetten, Bavaria',49.3601,10.7533,'',r'H[öo]fstetten'),('unterschwaningen','Unterschwaningen, Bavaria',49.0808,10.6195,'Our best reading of "Urierschwaningen" in the tree.',r'Urierschwaningen'),
('wassertrudingen','Wassertrüdingen, Bavaria',49.0399,10.5977,'',r'Wassertr[uü]dingen'),('bruckberg','Wüstendorf, Bavaria',49.3560,10.7000,'',r'W[uü]stendorf|Adelmannssitz'),
('oberreichenau','Oberreichenau, Saxony',50.5759,11.9893,'',r'Oberreichenau'),('unterreichenau','Unterreichenau, Saxony',50.5880,11.9850,'',r'Unterreichenau'),('wallengrun','Wallengrün, Saxony',50.6030,11.9730,'',r'Wallengr[uü]n'),
('pausa','Pausa, Saxony',50.5810,11.9970,'',r'Pausa'),('zeulenroda','Zeulenroda, Thuringia',50.6480,11.9810,'',r'Zeulenroda'),('greiz','Greiz, Thuringia',50.6570,12.1990,'',r'Greiz'),('tanna','Tanna, Thuringia',50.4960,11.8560,'',r'Tanna'),
('teltow','Teltow, near Berlin',52.4020,13.2706,'',r'Teltow'),('berlin','Berlin',52.5170,13.3889,'',r'Berlin'),
('erfurt','Erfurt',50.9871,11.0265,'',r'Erfurt'),('gotha','Gotha',50.9489,10.7018,'',r'Gotha'),
('rodelheim','Rödelheim, Frankfurt',50.1250,8.6070,'',r'R(ö|oe)delheim'),('bornheim','Bornheim, Frankfurt',50.1300,8.7110,'',r'Bornheim'),('bergen','Bergen-Enkheim',50.1560,8.7560,'',r'Bergen-Enkheim'),
('koppern','Köppern',50.2780,8.6420,'',r'K(ö|oe)ppern'),('heppenheim','Heppenheim',49.6430,8.6390,'',r'Heppenheim'),('lich','Lich, Hesse',50.5210,8.8190,'',r'Lich,'),('frankfurt','Frankfurt',50.1109,8.6821,'',r'Frankfurt'),
('deutschkreutz','Deutschkreutz, Austria',47.6000,16.6270,'',r'Deutschkreutz'),
('wolfshagen','Wolfshagen, Uckermark',53.4460,13.6380,'',r'Wolfshagen'),('gramenz','Gramenz, Pomerania',53.7790,16.4440,'Now Grzmiąca, Poland.',r'Gramenz'),('grunwald','Grünwald, Pomerania',53.8500,16.4500,'Near Grzmiąca, Poland. The exact spot is approximate.',r'Gr[uü]e?ne?wald|Grunwald'),
('radowisk','Klein Radowisk, West Prussia',53.2220,18.9750,'Now Małe Radowiska, Poland.',r'Radowisk'),('briesen','Briesen, West Prussia',53.2800,18.9480,'Now Wąbrzeźno, Poland.',r'Briesen'),
('hamilton','Hamilton, Ohio',39.3995,-84.5613,'',r'hamilton'),('columbus','Columbus, Ohio',39.9900,-83.0200,'',r'Columbus|Upper Arlington|Lewis Center'),('cincinnati','Cincinnati, Ohio',39.1031,-84.5120,'',r'Cincinnati'),
('valparaiso','Valparaiso, Indiana',41.4731,-87.0611,'',r'Valparaiso'),('salem','Salem, South Carolina',34.8890,-82.9740,'',r'Salem'),('charlotte','Port Charlotte, Florida',26.9760,-82.0900,'',r'Charlotte'),('baltimore','Baltimore, Maryland',39.2904,-76.6122,'',r'Baltimore'),('ypsilanti','Ypsilanti, Michigan',42.2411,-83.6130,'',r'Ypsilanti'),
('newyork','New York',40.7050,-74.0100,'',r'New York'),('bremen','Bremen',53.0793,8.8017,'',r'Bremen'),('hamburg','Hamburg',53.5460,9.9660,'',r'Hamburg|Harburg'),('harburg','Harburg, by Hamburg',53.4600,9.9800,'','$^'),('trelaver','St Dennis, Cornwall',50.3873,-4.8832,'','$^'),('tampa','Tampa, Florida',27.9450,-82.4650,'','$^'),('plymouth','Plymouth, England',50.3700,-4.1420,'',r'Plymouth'),
('abtloebnitz','Abtlöbnitz, Thuringia',51.0870,11.7040,'Mollschütz, with its mill, is the next village.','$^'),('schkolen','Schkölen, Thuringia',51.0418,11.8209,'','$^'),('leuna','Göhlitzsch, Leuna',51.3223,12.0341,'','$^'),('luckenwalde','Luckenwalde',52.0900,13.1700,'','$^'),('bernsgrun','Bernsgrün',50.5686,12.0447,'','$^'),
('alabama','Alabama',32.80,-86.80,'Our records give only the state, so the marker is in the middle of it.','$^'),('abbeville','Abbeville, South Carolina',34.1782,-82.3790,'Our records give only the district. The marker is on Abbeville, its main town.','$^'),('pickens','Pickens County, South Carolina',34.8834,-82.7074,'Our records give only the county. The marker is on Pickens, the county seat.','$^'),('scarolina','South Carolina',33.92,-80.9,'Our records give only the state, so the marker is in the middle of it.','$^'),('ncarolina','North Carolina',35.55,-79.4,'Our records give only the state, so the marker is in the middle of it.','$^'),('rabun','Rabun County, Georgia',34.8781,-83.401,'Our records give only the county. The marker is on Clayton, the county seat.','$^'),('hamiltonco','Hamilton County, Tennessee',35.18,-85.17,'Our records give only the county, which includes Chattanooga. The marker is in the middle of it.','$^'),('fairfax','Fairfax, Virginia',38.8462,-77.3064,'','$^'),('tucson','Tucson, Arizona',32.2226,-110.9747,'','$^'),('greenems','Greene County, Mississippi',31.2130,-88.6390,'Our records give only the county. The marker is between Leakesville and Neely.','$^'),('warrenri','Warren, Rhode Island',41.7290,-71.2828,'','$^'),('kansascity','Kansas City, Missouri',39.0997,-94.5786,'','$^'),('bandera','Bandera County, Texas',29.7455,-99.5553,'The census gives only the precinct. The marker is at Vanderpool, where Harley Smith said he was born.','$^'),('browntx','Brown County, Texas',31.7093,-98.9912,'Our records give only the precinct. The marker is at Brownwood.','$^'),('quinlan','Quinlan, Texas',32.9104,-96.1355,'','$^'),('belton','Belton, Texas',31.0560,-97.4642,'','$^'),
('husby','Husby, Sweden',60.3906,15.9986,'','$^'),('fulda','Fulda',50.5510,9.6750,'','$^'),('oberstoppel','Oberstoppel, near Hünfeld',50.7560,9.7060,'','$^'),('burghaun','Burghaun',50.6970,9.7240,'','$^'),('hedemora','Hedemora, Sweden',60.2770,15.9870,'','$^'),('garpenberg','Garpenberg, Sweden',60.3160,16.1900,'','$^'),('nysund','Nysund, Sweden',59.0970,14.3640,'The pin marks Åtorp, a village in the parish. The spot is approximate.','$^'),('mariestad','Mariestad, Sweden',58.7100,13.8230,'','$^'),('ludvika','Ludvika, Sweden',60.1496,15.1878,'','$^'),('rudskoga','Rudskoga, Sweden',59.0527,14.2665,'The pin marks the parish church.','$^'),('gullspang','Gullspång, Sweden',58.9833,14.1167,'','$^'),('stockholm','Stockholm',59.3290,18.0690,'','$^'),('portland','Portland, Oregon',45.5150,-122.6790,'','$^'),('tempelhof','Tempelhof, Berlin',52.4822,13.3897,'','$^'),('wiesbaden','Wiesbaden',50.0826,8.2400,'','$^'),('cedartown','Cedartown, Georgia',34.0153,-85.2539,'','$^'),('aragon','Aragon, Georgia',34.0453,-85.0575,'','$^'),('canton','Cherokee County, Georgia',34.2368,-84.4908,'The marker is on Canton, the county seat.','$^'),('stilesboro','Stilesboro, Bartow County, Georgia',34.1040,-84.9180,'The spot is approximate.','$^'),('chattanooga','Chattanooga, Tennessee',35.0456,-85.3097,'','$^'),('cassville','Cassville, Bartow County, Georgia',34.2451,-84.8524,'The county seat until the Civil War. The family may have lived outside town.','$^'),('cartersville','Cartersville, Bartow County, Georgia',34.1651,-84.7999,'Their post office. They may have lived outside town.','$^'),('wolfpen','Wolf Pen, Bartow County, Georgia',34.1700,-84.7000,'The spot is approximate.','$^'),('pinelog','Pine Log, Georgia',34.3470,-84.7340,'The spot is approximate.','$^'),('risingfawn','Rising Fawn, Georgia',34.7581,-85.5327,'','$^'),('newsalem','New Salem, on Lookout Mountain, Georgia',34.8146,-85.4707,'The spot is approximate.','$^'),('sulphursprings','Sulphur Springs, on the Georgia and Alabama line',34.6981,-85.5702,'The pin marks the cemetery.','$^'),('converse','Converse, Texas',29.5180,-98.3160,'','$^'),('washington','Washington, D.C.',38.9072,-77.0369,'','$^')]
PX=[(g[0],re.compile(g[5],re.I)) for g in GZ if g[5]!='$^'];GD={g[0]:g for g in GZ}
def find(s):
    if re.search(r'Philadelphia|Sheppey|Devon|Wiltshire|Launceston|Alabama|Minnesota|Mietersheim|Hannover|Vessels|Launceston',s): return None
    if not s.strip(): return None # no place recorded: say nothing
    for k,x in PX:
        if x.search(s): return k
def yr(s):
    m=re.search(r'\b(1[4-9]\d\d|20\d\d)\b',s or '');return int(m[1]) if m else None
KIND={'BIRT':'born','BAPM':'baptized','DEAT':'died','BURI':'buried','RESI':'lived','Arrival':'arrived','Departure':'left'}
L={}
for k,v in T.items():
    if k not in P: continue
    ev=[];b=d=None
    for a,dt,pl in v['events']:
        y=yr(dt)
        if a=='BIRT':b=y
        if a=='DEAT':d=y
    p=P[k];ds=re.match(r'^(\d{4})–(\d{4})',p['dates'])
    if ds: b,d=int(ds[1]),int(ds[2])
    if not b: continue
    for a,dt,pl in v['events']:
        y=yr(dt);g=find(pl)
        if not y or not g or a not in KIND or a=='BURI': continue
        if y<b-1 or (d and y>d+1): continue
        if a=='BIRT': y=b
        ev.append([y,g,KIND[a]])
    L[k]={'b':b,'d':d or b+70,'nd':0 if d else 1,'e':ev}
OV=json.load(open('data/lives_extra.json')) if os.path.exists('data/lives_extra.json') else {}
for k,o in OV.items():
    L.setdefault(k,{'b':o.get('b'),'d':o.get('d'),'nd':0,'e':[]})
    for q in('b','d'):
        if o.get(q): L[k][q]=o[q]
    if o.get('drop'): L[k]['e']=[e for e in L[k]['e'] if not any((x[0] in(None,e[0])) and (x[1] in (None,e[1])) for x in o['drop'])]
    if 'only' in o: L[k]['e']=o['only']
    L[k]['e']+=o.get('add',[])
for k,v in L.items():
    s=[]
    for e in sorted(v['e'],key=lambda e:(e[0],{'born':0,'died':9,'buried':10}.get(e[2],5))):
        if not s or s[-1][1]!=e[1] or e[2] in('born','died'): s.append(e)
    v['e']=s
L={k:v for k,v in L.items() if v['e'] and v['b']}
used={e[1] for v in L.values() for e in v['e']}
J=json.load(open('data/journeys.json'));used|={x for j in J for x in j['via']}
sheets=json.load(open('data/sheets.json'))
S=[[k,*ll(v['b'][0],v['b'][1]),*ll(v['b'][2],v['b'][3]),v['u']] for k,v in sheets.items()];S=[s for s in S if s[0].startswith('r-')];S.sort(key=lambda s:-s[5])
par=json.load(open('data/par.json'))
json.dump(par,open('data/par.json','w'))
f=lambda x,y: ll(-9343550.6+x*2.15,5403732.3-y*2.15)
PC={k:[f(*map(float,q.split(','))) for q in v.split()] for k,v in par.items()}
# land: cut each plot out of its survey section, and pin the old maps
SEC=json.load(open('research/land/sections.json'));LD=json.load(open('data/land.json'));OM=json.load(open('data/oldmaps.json'))
def cut(tw,n,ring):
    nw,ne,se,sw=SEC[tw][str(n)];return [[round((nw[i]*(1-u)+ne[i]*u)*(1-v)+(sw[i]*(1-u)+se[i]*u)*v,6) for i in(0,1)] for u,v in ring]
oa,ob=f(0,800),f(1040,0);OM['farm-1896']={'c':[[oa[1],ob[0]],[ob[1],ob[0]],[ob[1],oa[0]],[oa[1],oa[0]]]}
for g in LD['groups']:
    for p in g['plots']:p['g']=[[[q[1],q[0]] for q in PC[k]] for k in p.pop('par',[])]+[cut(*s) for s in p.pop('sec',[])]
    for m,_ in g['maps']+[[g['air'],0]]:
        if m not in OM or not glob.glob(f'static/maps/{m}.*'):print('NO PICTURE',m)
for s in LD['spots']:
    for m in [x[0] for x in s.get('maps',[])]+[s[a] for a in ['air'] if a in s]:
        if m not in OM or not glob.glob(f'static/maps/{m}.*'):print('NO PICTURE',m)
# houses: every one is somebody's, and rests on a record or source we hold
DI={d['id'] for d in json.load(open('data/documents.json'))}
for s in LD['spots']:
    assert s['near'] in(0,1,2) and (s['k']!='House' or s.get('src') and s.get('adr') and ', ' in s['n']),('house needs a town in its name, src and adr',s['id'])
    for q in s.get('src',[]):assert q in DI or q in FM['Q'],('NO SOURCE for the house',s['id'],q)
    for k in s['p']:assert k in P,('nobody we know',s['id'],k)
for l in LD['lost']:assert l['k'] in('House','Farm','Land') and all(k in P for k in l['p']) and all(d in DI or d in FM['Q'] for d in ([l['d']] if isinstance(l['d'],str) and l['d'] else l['d'])),('check this one',l['n'])
# do the journeys agree with the lives?
for j in J:
    for k in j['p']:
        if k in L:
            continue
        print('NO LIFE for traveler',k,'in',j['id'])
# burials: one id for each cemetery, and nobody without a source
BU=json.load(open('data/burials.json'));RI={r['file'].rsplit('.',1)[0] for r in json.load(open('capture/records/records.json'))}
for k,b in BU.items():
    if k not in P or (b['source'] not in FM['Q'] and b['source'] not in RI):print('NO SOURCE for the burial of',k)
    assert b['precision'] in('cemetery','town','region') and b['sure'] in('proven','probable','possible'),k
    b['id']=re.sub(r'[^a-z]+','-',(b['cemetery']+' '+b['place'].split(',')[0]).lower()).strip('-');m=re.search(r'(?:–|died )(\d{4})',P[k]['dates']);b['y']=int(m[1]) if m else 0
# parishes: which church each person's records put them in, and the faith that follows from it. The labels and colors for FAITH are in src/tree.js
FAITH='catholic lutheran united evangelical reformed anglican swedish methodist baptist other'.split();WHAT=['baptized','confirmed','married','buried from','member','had a child baptized','family book']
PF='data/parishes.json';PA=json.load(open(PF)) if os.path.exists(PF) else [];no=[];ids=set();FW={};FP={}
SK=set(json.load(open('data/app.json'))['skip']);PI={e['file'].rsplit('.',1)[0] for e in json.load(open('capture/period/period.json')) if e['file'] not in SK and os.path.exists('capture/period/'+e['file'])}
for i,g in enumerate(PA):
    n=str(g.get('id') or f'number {i+1}');bad=lambda m:no.append(f'  {n}: {m}')
    if n in ids:bad('this id is used twice')
    if not re.fullmatch(r'[a-z0-9-]+',str(g.get('id',''))):bad('the id must be small letters, numbers and dashes')
    ids.add(n)
    for f in('name','place'):
        if not g.get(f):bad('no '+f)
    if not all(isinstance(g.get(f),(int,float)) for f in('lat','lon')) or not(abs(g['lat'])<=90 and abs(g['lon'])<=180):bad('no usable lat and lon')
    if g.get('precision') not in('church','town'):bad(f"precision {g.get('precision')!r} is not church or town")
    if g.get('faith') not in FAITH:bad(f"unknown faith {g.get('faith')!r}. Use one of: {', '.join(FAITH)}")
    if g.get('image') and g['image'] not in PI:bad(f"no picture {g['image']!r} in capture/period/period.json")
    g['short']=g.get('short') or g.get('name','');g['books']=g.get('books') or [];g['people']=g.get('people') or []
    for b in g['books']:
        r=b.get('read');b['read']={True:'all','yes':'all','all':'all','part':'part','typed copy':'copy','printed copy':'copy','index':'index','no':'no','':'no',None:'no',False:'no'}.get(r,'?')
        if b['read']=='?':bad(f"church book {b.get('name')!r}: read is {r!r}, not all, part, typed copy, index or no")
    if not g['people']:print('NOBODY in parish',n)
    for e in g['people']:
        k=e['id']=str(e.get('id',''));e['date']=str(e.get('date') or '');m=re.search(r'\d{4}',e['date']);e['y']=int(m[0]) if m else 0
        if k not in P:bad(f'unknown person {k!r}');continue
        # nobody living: a death, or something more than 110 years ago
        if not re.search(r'–\s*\d{4}|died',P[k]['dates']) and (int(re.sub(r'\D','',k))<4 or min([int(y) for y in re.findall(r'\d{4}',P[k]['dates'])]+[e['y'] or 9999])>datetime.date.today().year-110):bad(f"{k} ({P[k]['name']}) may be living: no death, and nothing more than 110 years ago")
        if not e.get('source') or e['source'] not in FM['Q']:bad(f"{k} ({P[k]['name']}): source key {e.get('source')!r} is not in Q")
        if e.get('what') not in WHAT:bad(f"{k}: what is {e.get('what')!r}. Use one of: {', '.join(WHAT)}")
        if e.get('sure') not in('proven','probable','possible'):bad(f"{k}: sure is {e.get('sure')!r}, not proven, probable or possible")
        if e.get('faith','')!='':bad(f"{k}: faith on a person can only be empty, which means this line says nothing about what they believed")
        if e['date'] and not m:bad(f"{k}: no year in the date {e['date']!r}")
        # a possible entry may only mean we don't know which church, so it gives a color when nothing surer does
        if 'faith' not in e:(FP if e.get('sure')=='possible' else FW).setdefault(k,[]).append((e.get('what')!='baptized',e['date'] and e['y'] or 9999,e['date'],{'baptized':0,'married':1}.get(e.get('what'),2),g.get('faith')))
if no:sys.exit('STOPPED: data/parishes.json needs fixing\n'+'\n'.join(no))
# a baptism counts first, then whatever is closest to birth. Any other faith the records name comes after it
FW={k:list(dict.fromkeys(x[-1] for x in sorted(v))) for k,v in {**FP,**FW}.items()}
A={'parishes':PA,'faith':FW,'burials':BU,'land':{'groups':LD['groups'],'spots':LD['spots'],'lost':LD['lost'],'maps':OM},'places':{g[0]:[g[1],g[2],g[3],g[4]] for g in GZ if g[0] in used},'lives':{k:[v['b'],v['d'],v['nd'],v['e']] for k,v in L.items()},'journeys':J,'sheets':S}
open('site/atlas-data.js','w').write('// Generated by scripts/build_map.py. Do not edit by hand.\nwindow.ATLAS='+json.dumps(A,ensure_ascii=False,separators=(',',':'))+';\n')
# the relief and the old maps, wrapped in scripts so the page also works from a plain folder
import base64
os.makedirs('site/basemap',exist_ok=True);shut=set(os.listdir('site/basemap'))-set(os.listdir('static/basemap'))
for n in [s[0] for s in S]+list(OM):
    q=glob.glob(f'static/sheets/{n}.webp')+glob.glob(f'static/maps/{n}.*')
    if not q:print('NO PICTURE',n);continue
    o=f'i-{n}.js';shut.discard(o);open('site/basemap/'+o,'w').write(f'BASEPIC({json.dumps(n)},"{base64.b64encode(open(q[0],"rb").read()).decode()}")')
for o in shut:os.remove('site/basemap/'+o)
print('people on map',len(L),'of',len(P),'places',len(A['places']),'journeys',len(J))
un={}
for k,v in T.items():
    for a,dt,pl in v['events']:
        if pl and not find(pl): un[pl]=un.get(pl,0)+1
print('unplaced:',list(un)[:200])
