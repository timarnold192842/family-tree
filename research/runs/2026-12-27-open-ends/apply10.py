"Two ships, George Erwin's farm, and the Grigg twin who was a nephew. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-27-open-ends/';a,b=free_keys(2)
LI='U.S. government record, public domain. Film of the National Archives, on the Internet Archive.'
B=D+'bay-arrivals/'
record(a,'1890-06-20-ship-rhein-mathilde-ferdinand','1890-06-20','Mathilde, 22, and Ferdinand, 50','Passenger list',
"The ship Rhein reached Baltimore from Bremen on June 20, 1890. Mathilde \"Pommranning,\" 22, a servant, is on the list, and the next line is Ferdinand, 50, a laborer, with the same surname. She may be our Matilda, who told one census she came in 1891. If so, Ferdinand could be her father. On another sheet Hermann Pomerening, 25, was on his way to Michigan.",
[19],'Baltimore, Maryland','Passenger list of the ship Rhein, Baltimore, June 20, 1890, sheets 4 and 6, numbers 178, 317 and 318. National Archives microfilm M255, reel 47. Internet Archive','https://archive.org/details/passengerlis18200047unit/page/n398/mode/1up',
[(B+'1890-baltimore-rhein-pommranning-mathilde-ferdinand-crop.jpg',0,0,.72,1),(B+'1890-baltimore-rhein-pomerening-hermann-to-michigan-crop.jpg',0,0,.72,1)],
[('Mathilde and Ferdinand','Numbers 317 and 318. Two little marks under her surname repeat it for him.',0,.04,.33,.44,.78),('Hermann, bound for Michigan','Number 178, on another sheet.',1,.02,.2,.62,.52)],
unsure="The list doesn't say how any of them were related, and nothing ties this Mathilde to Herman Draves. The middle of the surname is hard to read. A rival, Mathilde Pommering, 22, landed at Baltimore a year earlier, but she seems to have been the wife of an August in Ann Arbor.",
original='317 Mathilde Pommranning, 22, f, Servant\n318 Ferdinand ", 50, m, Laborer\n\n178 Hermann Pomerening, 25, m, Labor[er], Michigan',width=2200,licence=LI,publisher='National Archives, scanned by the Internet Archive')
record(b,'1873-03-03-bark-marco-polo-michael-zoellmann','1873-03-03','Michael Zoellmann and Andres, 16','Passenger list',
"The bark Marco Polo reached New York from Bremen on March 3, 1873. Michael Zoellmann, 47, a laborer, was in steerage with Andres, 16. No wife or daughters are with them. By the family tree, Florentine left Hamburg that August.",
[42],'New York','Passenger list of the bark Marco Polo, New York, March 3, 1873, list 157, numbers 178 and 179. National Archives microfilm M237, reel 372. Internet Archive','https://archive.org/details/passengerlistsof0372unit/page/n87/mode/1up',
[(B+'1873-new-york-marco-polo-zoellmann-michael-andres-crop.jpg',0,.08,1,1)],[('Michael and Andres','"do" means ditto: the same surname.',0,.04,.55,.7,.86)],
unsure="The list doesn't say that Andres was his son. Our Michael would have been 46.",
original='178 Michael Zoellmann, 47, m, labourer, Germany\n179 Andres do, 16, m',width=2200,licence=LI,publisher='National Archives, scanned by the Internet Archive')
F['E']['19'][1]+=a;F['E']['42'][1]+=b
def note(i,x,y):
    r=next(r for r in F['P'] if r[0]==i);assert x in r[4],(i,x);r[4]=r[4].replace(x,y)
note(19,"She told each census something different.","She told each census something different. A Mathilde of 22 with a surname like Pommeranning landed at Baltimore in June 1890, with a Ferdinand, 50, on the next line. If that was her, he may have been her father. We have no record that gives her maiden name. It comes from the family's online tree.")
F['P']=[(r if r[0]!=36 else r[:4]+[r[4]+" The tree has him landing in New York in 1854, but that can't be right: his children were born in Germany from 1867 to 1883."]+r[5:]) for r in F['P']]
note(42,"The tree has him landing in New York from Bremen on March 3, 1873, but he died","He landed in New York from Bremen on March 3, 1873, with Andres, 16, probably a son. He died")
for i in('38','39'):F['GR'][i][1]+=" A Ferdinand Pomerening, who landed with a Mathilde of the right age in 1890, is a better guess."
F['GR']['45'][1]="In 1880 Ernest, 4, is William Grigg's son, and Martha is William's wife. In 1910 the census marks both of them as in a first marriage, 44 years long, and Ernest was born ten years into it. Martha said she had borne seven children. The censuses name eight as William's, but one of those, Thomas, was probably a nephew. No page calls Ernest her son outright."
n=0
for r in R:
    if r['file']=='1880-06-17-census-merritt-grigg.jpg':
        r['unsure']="The page letter is not visible. A bracket joins William and Thomas, both 6, as if they were twins. But Martha later said she had seven children, not eight, and in 1900 a nephew, Thomas R. Hawes, 26, was living with them. The Thomas here was probably that nephew.";r['text']=r['text'].replace('and the three youngest in Michigan, which dates','and the page says the three youngest were born in Michigan, which dates');n+=1
assert n==1
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();per=json.loads(raw)
Image.open(D+'erwin/1878-caradoc-atlas-map-crop-george-erwin.jpg').convert('RGB').save('capture/period/1878-caradoc-atlas-george-erwin-farm.jpg',quality=88)
per.append(dict(file='1878-caradoc-atlas-george-erwin-farm.jpg',date='1878',title="George Erwin's farm in Ontario",kind='Map',text="Look at the top left. George Erwin's farm is on lot 14, with a house and an orchard drawn on it. His daughter Martha had grown up in this township and was in Michigan by then. Peter Portsmouth, two lots down, was married to George's sister Rachel, by one researcher's account.",people=[90,91,45],place='Caradoc Township, Middlesex County, Ontario',source='Illustrated Historical Atlas of the County of Middlesex, Ontario, 1878, page 58. McGill University Library, on the Internet Archive',url='https://archive.org/details/McGillLibrary-rbsc_county-atlas-maps-middlesex_elfG1148M5H31878-22647/page/n70/mode/1up',licence='Printed in 1878. Public domain.',regions=[],original='',english='',unsure=''))
lay=dict(indent=1) if raw[:300].count('\n')>=2 else {}
open(P,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,**lay)+('\n' if raw.endswith('\n') else ''))
save()
