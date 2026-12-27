"Fixes from the claim checker, Tim's side. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
C=json.load(open('research/runs/2026-12-27-near-links/claims-tim/claims.json'));rows={str(r[0]):r for r in F['P']}
OVER={37:"from about 1850, by a page compiled from Ontario records,",59:"His first wife was Anna Sophia Pickert. She had died by 1770.",
 74:"He had died by 1605, when his daughter Anna had a guardian, and his widow had married again.",
 83:"In 1541 a Hans Noltell had a farm at Unterreichenau.",84:"He was said to have left five thalers to the late pastor's youngest son, and his children disputed it.",
 55:"His headstone is in the churchyard, with a verse on it by the hymn writer Isaac Watts.",91:"In 1574 he was a warden of the town's common chest."}
n=0;skip=[]
for i,c in enumerate(C):
    b=OVER.get(i,c['replace_with'])
    if b.startswith('(Keep') or 'Keep the words' in b:skip.append(i);continue
    assert '(Add' not in b and '(Put' not in b,(i,b)
    c['where']=str(c['where']);r=rows[c['where']];a=c['now'];assert r[4].count(a)==1,(i,c['where'],r[4].count(a),a);r[4]=r[4].replace(a,b);n+=1
print('rewrote',n,'kept',skip)
F['FD']['33'][1]='Aug 10, 1915';F['TR']['33']['c']='Heart and circulation'
F['FD']['46'][0]='Nov 15, 1837'
def e(i,k):
    x=F['E'].setdefault(i,[1,''])
    if k not in x[1]:x[1]+=k
e('180','7');e('181','7');F['E']['24577']=[1,'ᒍ']
a,b,c3,d4,e5=free_keys(5)
PUB='Saxon State Archive, Dresden, 12613 Gerichtsbücher, GB AG Pausa Nr. ';N="The archive doesn't allow its pages to be shown without permission."
card(a,'How to Do Things, with a List of Residents of Monitor and nearby townships, Bay County, Michigan, 1919','The Farm Journal, on the Internet Archive','1919','https://archive.org/details/baycountymichiga00unse/page/n50/mode/1up',["Page 23: John M. Arnold, wife Mary, children Adam, Alfred and Edmund. He owned 100 acres on road 71, Monitor Township, and had a Bell telephone.","The page itself is with the pictures of places."],['16','17'])
card(b,'1920 U.S. census, Merritt Township, Bay County, Michigan, family 132','National Archives, scanned by the Internet Archive','1920','',["Mable, 16, is listed as a granddaughter in the house of William and Martha Grigg."],['11','44','45'])
card(c3,'Mühltroff court book no. 062: the Pragers\' farm, 1623',PUB+'062','December 3, 1623','https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=909e9242-78c9-4cde-abeb-56cee135793e#digitalisat',["The heirs of Adam Prager and his wife Ursula, both dead, sold their farm at Wallengrün to two of their own, Gall Undeutsch and Peter Lang.","The price was 1,600 thalers. The buyers said that was far too dear, and it was cut to 1,400.",N],['12288','6144'])
card(d4,'Royal Cornwall Gazette, January 28, 1871: the death of Mary Meager','A transcript online. We haven\'t seen the newspaper page','January 28, 1871','',["January 28, 1871: Mary, wife of Mr. Thomas Meager, died on January 22 at Tredruston, St Breock, aged 77."],['178','179'])
card(e5,'Bay City directory, 1929, from a typed copy','Typed copy of the city directory','1929','',['Arthur Arndt worked at Schmidt Tire Shop on North Water Street.'],['10'])
e('10',e5);e('178',d4);e('179',d4);e('16',a);e('17',a);e('11',b);e('12288',c3)
for c in S:
    if c['key']=='ᒧ':c['facts'][1]=c['facts'][1].replace("sold her land to her children for 100 gulden:","sold her land to her children for 100 gulden, because working it had got too hard for her:")
    if c['key']=='ᓘ':c['facts'].insert(3,"He was said to have left five thalers to the youngest son of the late pastor. The heirs disputed it, and the court held the money.")
    if c['key']=='n':c['note']=(c['note']+" The Army and Dow Pacific come from the obituary too. We hold no copy to check.").strip()
for i,x in(('38',' Matilda was probably not their daughter.'),):
    assert x in rows[i][4];rows[i][4]=rows[i][4].replace(x,'')
save()
