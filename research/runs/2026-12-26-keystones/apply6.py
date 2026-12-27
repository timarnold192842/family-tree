"Burials from death certificates and open cemetery lists. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
G='research/runs/2026-12-26-keystones/graves/';n=json.load(open(G+'burials-new.json'));p='data/burials.json';b=json.load(open(p));K=iter(free_keys(8))
a,c,d,e,f=[next(K) for _ in range(5)]
card(a,'Rose Anderson burial index, Bay County, Michigan: Fremont Cemetery','Bay County MIGenWeb','No date','https://bay.migenweb.org/rosebkIII_25.html',['A typed list of graves made by a volunteer.','John G. Arnold, August 24, 1828, to July 30, 1900, with his wife, Anna Barbara.','George Frederick Zill, died October 15, 1887.','Anna Barbara Zill, born August 10, 1805. The list says she died in November 1885. Our tree says 1888.'],['32','33','66','67'])
card(c,'Grigg family page: burials at Christ Church, Delaware, Ontario','Compiled by James Cobban','No date','https://www.jamescobban.net/FamilyTree/Person.php?idir=4571&lang=en-US',['Robert Grigg and Mary Ann are in plot 14-2 at Christ Church Anglican Cemetery.','He took it from a list of the stones made by the Ontario Genealogical Society.','We have not seen the list or the stones.'],['88','89'])
card(d,'Erwin family page: burials at Tiffany Cemetery, Delaware, Ontario','Compiled by James Cobban','No date','https://www.jamescobban.net/FamilyTree/Person.php?idir=8670&lang=en-US',['George Erwin Sr. and Jane are side by side at Tiffany Cemetery, in plots 4-2 and 4-3.','He took it from a list of the stones.','We have not seen the list or the stones.'],['180','181'])
card(e,'Nationwide Gravesite Locator: Robert Owen Lee','U.S. Department of Veterans Affairs','2020','https://gravelocator.cem.va.gov/',['Robert Owen Lee is at Fort Sam Houston National Cemetery, section COL-3, row W2, site D134.','Born February 15, 1937. Died August 31, 2020.'],['k6'])
card(f,'Bellevue Cemetery, Clay County, Texas: list of stones','TXGenWeb','No date','https://www.txgenwebcounties.org/clay/cemeteries/Bellevue.html',['J. M. Lindsey, November 23, 1826, to December 21, 1915.','The initials and years fit James Monroe Lindsey. The list gives no first name.'],['h84'])
key={'32':a,'66':a,'67':a,'88':c,'89':c,'180':d,'181':d,'k6':e,'h84':f}
skip={'6','h12','h18','h19','h35','h37','h144'} # search results only, or a source that doesn't match
town={'34':'A cemetery in Monitor Township','35':'A cemetery in West Bay City','37':'A cemetery in Beaver Township','h5':'A cemetery in Tucson'}
new=better=0
for k,v in n.items():
    if k in skip:continue
    q={x:v[x] for x in('cemetery','place','lat','lon','precision','sure')};q['cemetery']=q['cemetery'] or town[k];q['source']=key.get(k) or v['source'];assert q['source'] in F['Q'],k
    if v.get('note'):q['note']=v['note']
    if k=='46':q['sure']='possible';q['note']='Buried on May 13, 1914. The certificate says Eykemeyer Cemetery. We think that was an old name for Green Ridge, but we haven\'t checked it.'
    if k in b:better+=1
    else:new+=1
    if k in F['E'] and F['E'][k] and q['source'] not in F['E'][k][1]:F['E'][k][1]+=q['source']
    b[k]=q
save();open(p,'w',encoding='utf-8').write(json.dumps(b,ensure_ascii=False,indent=1));print(new,'new',better,'better',len(b),'in all')
