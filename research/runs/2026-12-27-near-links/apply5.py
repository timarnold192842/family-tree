"Emma Kleinert, a maid at 18. Run once, December 27, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-27-near-links/michigan-index/';a,b=free_keys(2)
record(a,'1900-census-emma-kleinert-portsmouth','1900','Emma Kleinert, house maid, 18','Census',"In 1900 Emma Kleinert, 18, was a live-in maid for Herman Ruterbusch, a farmer in Portsmouth Township, whose family in the house came to eight. She was born in Michigan in April 1882, to parents born in Germany. That fits our Emma: her death certificate says she was born in Michigan on April 3, 1882, to parents born in Germany.",[23],'Portsmouth Township, Bay County, Michigan','1900 U.S. census, Portsmouth Township, Bay County, Michigan, enumeration district 57, sheet 8A, line 39. National Archives film T623, reel 702. Internet Archive','https://archive.org/details/12thcensusofpopu702unit/page/n67/mode/1up',[(D+'1900-portsmouth-kleinert-emma-house-maid-crop.jpg',0,0,1,1)],[('Emma Kleinert, servant','House maid, 18, born in April 1882.',0,.1,.925,.96,.99),('The Ruterbusch family','She worked for them and lived with them.',0,.05,.26,.96,.92)],unsure="The page doesn't name her parents. Another Emma Kleinert, a year older, was at home with her widowed mother in the same township, so she and the maid are two people.",original='31 Ruterbusch, Herman, head, 47, farmer\n39 Kleinert Emma, servant, Apr 1882, 18, single, Michigan; parents born in Germany; house maid',width=2600,licence='U.S. census. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, scanned by the Internet Archive')
F['E']['23'][1]+=a
def note(i,x,y):
    r=next(r for r in F['P'] if r[0]==i);assert x in r[4],(i,x);r[4]=r[4].replace(x,y)
note(23,"Ernest's obituary names Emma Kleinert as his first wife.","In 1900 she was very probably the Emma Kleinert, 18, who was a live-in maid on a farm in Portsmouth Township. Ernest's obituary names Emma Kleinert as his first wife.")
note(46,"His son didn't know the names of Frederick's parents.","His son didn't know the names of Frederick's parents. In 1920 his son William, and an August who is probably another son, were both down as born in Berlin, with fathers born there too. That may only have meant Prussia.")
note(23,"By the tree, they married on Christmas Eve 1901, and in 1912 Ernest married again.","By the tree, they married on Christmas Eve 1901, when she was 19, but her death certificate says she married at 18. The tree has Ernest marrying again in 1912.")
note(46,"The 1896 atlas shows his 40 acres, with a house.","The 1896 atlas shows his 40 acres, with a building, and 40 more nearby that were probably his too, under \"Kleinhart.\"")
card(b,'1920 U.S. census, Merritt Township, Bay County, Michigan: William and August Kleinert','National Archives film T625, reel 754, on the Internet Archive','1920','',["William Kleinert, 48, came in 1877, born in Berlin, father born in Berlin.","August Kleinert, 44, a widower, came in 1877, born in Berlin, father born in Berlin.","Neither page names the father."],['46'])
F['E']['46'][1]+=b+('' if 'O' in F['E']['46'][1] else 'O')
for i,w in(('46','him'),('47','her')):F['GR'][i][1]=f"Emma's 1908 death certificate names {w}, but it was written down long after she was born."
edit('src/old/page.html',("<h3>Mabel at the farm</h3><p>","<h3>Mabel at the farm</h3><p>In 1900 Emma Kleinert, a farmer's daughter, was very probably the maid of 18 by that name who lived with a farm family of eight in Portsmouth Township. She married Ernest Grigg about a year later.</p><p>"),("Emma's death certificate, the 1910 and 1920 censuses, and two obituaries","Emma's death certificate, the 1900, 1910 and 1920 censuses, and two obituaries"))
import json
raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw);app['story']['1910']['docs'].insert(0,'1900-census-emma-kleinert-portsmouth')
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
save()
