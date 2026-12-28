# Rebuild the whole site:  python3 scripts/build.py
import json,csv,os,shutil,subprocess,sys,re,datetime
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
# files nothing generates: portraits, the base map, the map engine, the Ancestry records list. Relief and old maps go in through build_map.py
os.makedirs('site',exist_ok=True);shutil.copytree('static','site',dirs_exist_ok=True,ignore=shutil.ignore_patterns('sheets','maps'))
for d in('sheets','maps'):shutil.rmtree('site/'+d,ignore_errors=True)
for f in os.listdir('capture/originals'):
    os.makedirs('site/documents',exist_ok=True);o='site/documents/'+f
    if not os.path.exists(o):shutil.copy2('capture/originals/'+f,o)
if subprocess.run([sys.executable,'scripts/build_map.py']).returncode:sys.exit(1)  # it has said why
D=json.load(open('data/family.json'))
s=json.dumps(D,ensure_ascii=False);assert not re.search(r'\b\d{3}-\d{2}-\d{4}\b',s),'looks like a Social Security number'
open('site/data.js','w').write('// Generated from data/family.json by scripts/build.py. Do not edit by hand.\nwindow.FAMILY=JSON.parse('+json.dumps(json.dumps(D,ensure_ascii=False,separators=(',',':')),ensure_ascii=False).replace('</','<\\/').replace('\u2028','').replace('\u2029','')+');\n')
# the page itself is built by build_app.py

LV={3:'Documented',2:'Partly documented',1:'Tree only'};LV_R='Records cited on Ancestry, not read by us'
with open('site/evidence-log.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);GN=['Disproven','Unresolved','Possible','Probable','Proven'];CK=set(D.get('CK',[]))
    w.writerow(['Person number','Person','Dates','Link to their child','Why that grade','What would settle it','Checked by a person','Confidence about the person','Sources','Links'])
    for p in D['P']+D['KP']+D.get('HP',[])+D.get('CP',[]):
        k=str(p[0]);e=D['E'].get(k) or ([2,'R'] if k in D['REC'] else [1,'t'])
        q=[D['Q'][c] for c in e[1]];gr=D.get('GR',{}).get(k) or [];w.writerow([k,p[2],p[3],GN[gr[0]] if gr else '',gr[1] if len(gr)>1 else '',gr[2] if len(gr)>2 else '',('yes' if k in CK else 'no') if gr and gr[0]==4 else '','Told to us by the family' if (e[0]==1 and e[1][:1]=='x') else LV_R if e[1]=='R' else LV[e[0]],'; '.join(x[0] for x in q),' ; '.join(x[1] for x in q if x[1])])
print('built',len(D['P'])+len(D['KP'])+len(D.get('HP',[]))+len(D.get('CP',[])),'people')
