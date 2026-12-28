"Four old maps of the Swedish farms, and seven farms on the Places map. Run once."
import sys,json;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-28-overnight/sweden/';k=free_keys(4)
PD='Old official map. Scan from Arkivkopia, on the Internet Archive, which gives no licence line.'
def m(key,id,date,title,text,people,place,source,url,img,regions,unsure=''):
    record(key,id,date,title,'Map',text,people,place,source,url,[(D+img,0,0,1,1)],regions,unsure=unsure,licence=PD,publisher='Internet Archive',width=1760)
m(k[0],'1898-map-hedemora-annestrand-farms','1898','Every Annestrand farm on one map',
 "This is the country between Husby and Hedemora, surveyed in 1894. Erik August Johansson was born four years later. Örängarna, where he lived when he married, is left of the river. Frida grew up at Ytternora, two miles north of it on the same side. The farm they owned by 1930 was at Bergsgärde, just above Öfvernora. Vibberbo, where his parents were farming in 1900, is at the lower right.",
 ['k8','k9','k16','k17','k18','k36'],'Husby and Hedemora, Sweden','General Staff map of Sweden, sheet 90, Hedemora (1898; surveyed 1894, main roads updated 1934)','https://archive.org/details/arkivkopia.se-general-J243-90-5','1898-hedemora-annestrand-farms-crop.jpg',
 [('Örängarna',"Erik August's home when he married in 1924.",0,.095,.535,.25,.585),('Ytternora',"Frida's parents' farm.",0,.14,.38,.285,.42),('Bergsgärde','The farm Erik August owned by 1930. Stig was born while they lived here.',0,.10,.225,.22,.255),('Vibberbo',"Erik August's parents were here in 1900.",0,.57,.78,.70,.825)],
 "The map marks villages, not whose farm is whose.")
m(k[1],'rudskoga-map-guttebol','1864 to 1867',"Östra Guttebol, by the lake",
 "Ö. Guttebol on the right is Östra (East) Guttebol. Olof Hildebrand Olsson was a tenant farmer there in 1900 and owned a farm there by 1910. His daughter Elin was Nils Olsson's mother. The water is lake Skagern. The letter G stands beside farms.",
 ['k42','k43','k21'],'Rudskoga, Sweden','District economic map (Häradsekonomiska kartan), Rudskoga sheet','https://archive.org/details/arkivkopia.se-harad-J112-64-11','rudskoga-guttebol-crop.jpg',
 [('Östra Guttebol','Several farms.',0,.75,.27,.99,.42)],
 "The archive dates the sheet 1864 to 1867, but it shows a railway station, so it may be later. We don't know which of the farms was Olof's. That G means a farm is our reading.")
m(k[2],'1883-map-vaglosa-rudskoga','1883 to 1895','The village of Väglösa',
 "Johan Gustaf Andersson owned a farm at Väglösa in 1880, when his daughter Kristina Albertina was ten. The map was made within the next fifteen years. It has a cluster of farms along the road, and three more to the south.",
 ['k86','k43'],'Rudskoga, Sweden','District economic map (Häradsekonomiska kartan), Visnum sheet','https://archive.org/details/arkivkopia.se-harad-J112-64-6','1883-visnum-vaglosa-crop.jpg',
 [('Väglösa','The farms along the road.',0,.27,.25,.55,.62)],"We don't know which farm was his. The dates are the archive's.")
m(k[3],'nysund-map-billinge','about 1900','Billinge, where Rut worked as a maid',
 "Rut Byfelt was 20 and living at Billinge in 1930, down as a maid. Her stepfather, Karl Johan Byfelt, was a tenant farmer there. This older map shows one big house at the end of a straight tree-lined road, with a garden, barns, and a dairy across the field. We don't know which of the buildings they lived in.",
 ['k11','k23'],'Nysund, Sweden','District economic map (Häradsekonomiska kartan), Nysund sheet','https://archive.org/details/arkivkopia.se-harad-J112-64-7','nysund-billinge-crop.jpg',
 [('Billinge','The main house and its garden.',0,.44,.31,.70,.44),('Mejeri','The dairy.',0,.10,.36,.25,.43)],"The archive gives no date for the sheet. The date here is a guess.")
for ids,c in((('k8','k9','k16','k17','k18','k36'),k[0]),(('k42','k43','k21'),k[1]),(('k86',),k[2]),(('k11','k23'),k[3])):
    for i in ids:F['E'][i][1]+=c
save()
p='data/land.json';s=open(p,encoding='utf-8').read();d=json.loads(s)
new=[('orangarna','The Lars Ols farm, Örängarna',[16.04588,60.32608],'1898-map-hedemora-annestrand-farms'),('ytternora','The farm at Ytternora, Husby',[16.03613,60.35507],'1898-map-hedemora-annestrand-farms'),('bergsgarde','The farm at Bergsgärde, Husby',[16.03021,60.37368],'1898-map-hedemora-annestrand-farms'),('vibberbo','The farm at Vibberbo, Hedemora',[16.10774,60.31433],'1898-map-hedemora-annestrand-farms'),('guttebol','The farm at Östra Guttebol, Rudskoga',[14.2907,59.0652],'rudskoga-map-guttebol'),('vaglosa','The farm at Väglösa, Rudskoga',[14.27628,59.11333],'1883-map-vaglosa-rudskoga')]
lines=[]
for id,n,at,mp in new:
    l=[x for x in d['lost'] if x['n']==n];assert len(l)==1,n;l=l[0]
    ds=l['d'] if isinstance(l['d'],list) else [l['d']]
    lines.append(dict(id=id,k='Farm',n=n+(', Hedemora' if id=='orangarna' else ''),f='k',at=at,p=l['p'],y=l['y'],near=1,x=l['x']+' The pin marks the village. We don\'t know which house was theirs.',adr=l['adr'],src=[mp]+ds))
    row=[r for r in s.split('\n') if '"'+n+'"' in r];assert len(row)==1,n;s=s.replace(row[0]+'\n','')
lines.append(dict(id='billinge',k='Farm',n='The farm at Billinge, Nysund',f='k',at=[14.36458,59.13804],p=['k11','k23'],y=[1930,1934],near=1,x="Karl Johan Byfelt, Rut's stepfather, was a tenant farmer here in 1930, and Rut was a maid. She still gave Billinge as home when she married Nils in 1934. The pin marks the farm. We don't know which house was theirs.",adr='Billinge, Nysund, Sweden',src=['nysund-map-billinge','β','μ']))
a='  {"id": "menna",';assert s.count(a)==1
s=s.replace(a,''.join('  '+json.dumps(x,ensure_ascii=False)+',\n' for x in lines)+a);json.loads(s);open(p,'w',encoding='utf-8').write(s)
edit('src/old/page.html',("and she came from her parents' farm at Ytternora.</p><p>By 1930","and she came from her parents' farm at Ytternora. The two villages were about two miles apart, on the same side of the river.</p><p>By 1930"))
p='data/app.json';raw=open(p,encoding='utf-8').read();i=raw.index('"1924": {');d0='"undated-husby-from-the-air"';j=raw.index(d0,i);raw=raw[:j+len(d0)]+', "1898-map-hedemora-annestrand-farms"'+raw[j+len(d0):];json.loads(raw);open(p,'w',encoding='utf-8').write(raw);print(k)
