"The Arnolds counted twice in 1880, and what the settlers found at Frankenlust. Run once, December 27, 2026."
import sys,json,re,shutil;sys.path.insert(0,'scripts')
from records import *
B='research/runs/2026-12-27-open-ends/bavarians/'
k=free_keys(1)[0];M=B+'1880-monitor-arnoldt-george-second-household.jpg'
record(k,'1880-06-24-census-monitor-arnold','1880-06-24','The Arnolds counted again, in Monitor','Census',
"Nineteen days after the census found the Arnolds in West Bay City, another census taker wrote down the same family on a farm in Monitor Township. The county history of 1905 names the six children who grew up: Margaret, Barbara, George, Maria, Anna and John Michael. All six are here. The census taker made John Michael 13, though he was about to turn 12, and put Prussia for Bavaria.",
[32,33,16],'Monitor Township, Bay County, Michigan','1880 U.S. census, Bay County, Michigan, National Archives microfilm T9, reel 571, enumeration district 24, page 31, lines 42-49. Internet Archive','https://archive.org/details/10thcensus0571unit/page/n774/mode/1up',
[(M,.17,.035,.94,.155),(M,.17,.785,.94,.905)],
[('The Arnold family','Family 291, lines 42 to 49. The name is written Arnoldt.',1,.2,.797,.925,.897),('Michael, 13','John Michael Arnold, already down as a farmer.',1,.24,.882,.925,.898),('Place and date','Monitor Township, June 24, 1880.',0,.3,.115,.86,.152)],
unsure='That this is the same family is our conclusion. The names of the children match the 1905 history one by one. The ages are off by a year or more, and Barbara is 19 where we would expect about 22.',
original='42 Arnoldt George, W, M, 50, farmer, Prussia\n43 Barbary, W, F, 50, wife, keeping house, Prussia\n44 Margret, W, F, 25, daughter, Michigan\n45 Barbary, W, F, 19, daughter, Michigan\n46 George, W, M, 18, son, farmer, Michigan\n47 Mary, W, F, 16, daughter, Michigan\n48 Annie, W, F, 15, daughter, Michigan\n49 Meichael, W, M, 13, son, farmer, Michigan',
licence='U.S. government record, public domain. The Internet Archive item shows no licence statement of its own.',publisher='National Archives, scanned by the Internet Archive')
for p in('16','32','33'):F['E'][p][1]+=k
n=0
for r in R:
    if r['file'] in('1880-06-05-census-west-bay-city-arnold.jpg','1880-06-05-census-arnold-family.jpg'):
        r['text']+=' "Elisabeth" is probably Barbara E., under her middle name. The family was counted a second time that month, on a farm in Monitor Township.';n+=1
    if r['file']=='1870-06-11-census-arnold-family.jpg':r['text']+=" The girl is Barbara. The boy's name is hard to read. The 1905 county history names a son Michael who died, and he may be this twin.";n+=1
assert n==3
for r in F['P']:
    if r[0]==32:r[4]+=' In June 1880 the census counted him twice, in West Bay City and on his Monitor farm.'
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();per=json.loads(raw)
def pic(src,file,date,title,text,people,place,source,url,lic,orig,eng):
    im=Image.open(B+src).convert('RGB');im.thumbnail((2200,2800));im.save('capture/period/'+file,quality=86)
    per.append(dict(file=file,date=date,title=title,kind='Newspaper',text=text,people=people,place=place,source=source,url=url,licence=lic,regions=[],original=orig,english=eng,unsure=''))
BSB='Kirchliche Mittheilungen aus und über Nord-Amerika, 1852, Bavarian State Library (Bayerische Staatsbibliothek), Munich'
U='https://www.digitale-sammlungen.de/view/bsb10360827';NC='No copyright. The library allows non-commercial use only.'
pic('1852-loehe-p65-frankenlust-crop.jpg','1852-loehe-newsletter-frankenlust.jpg','1852','Frankenlust, as described to people back home',"Pastor Löhe's mission paper told readers in Bavaria about Frankenlust in 1852, a year before the Arnolds and Gerhäusers sailed. It gives the founding day, the price of land and the state of the road. None of our families is named in it.",[32,33,68,70],'Frankenlust, Michigan',BSB+', no. 9, columns 65 and 66',U,NC,
'Am 4. Julius 1848, am Festtag der amerikanischen Freiheit, an welchem das Land rings von Böller- und Flintenschüßen zur Freudenfeier erscholl, zogen 17 größtentheils arme Franken unter Anführung eines treuen Pastors, des Hannoveraners Ferd. Sievers, auf ein durch Freundeshände für sie erkauftes Areal von 600 bis 700 acres.',
'On July 4, 1848, the feast of American freedom, when the land all around rang with the shots of mortars and muskets in celebration, 17 Franconians, most of them poor, led by a faithful pastor, Ferdinand Sievers of Hanover, moved onto 600 to 700 acres that friends had bought for them.')
pic('1852-loehe-p85-tears-and-the-woods-crop.jpg','1852-loehe-newsletter-tears-and-woods.jpg','1852','"It isn\'t prettier than in Germany, but it\'s better"',"The same paper printed a letter from a man in Saginaw City who had been badly homesick. He describes the woods, the fallen trees and the poor huts that newcomers found.",[32,33,68,70],'Saginaw City, Michigan',BSB+', no. 11, column 85',U,NC,
'Schöner ist\'s nicht, als in Deutschland, aber beßer ist\'s. ... Der Anblik ist so armselig und traurig, daß die Leute, wenn sie hereinkommen, oft mit großen Erwartungen von dem herrlichen Lande, in Thränen ausbrechen und sich gar nicht zufrieden geben wollen. ... Eine öde Stille herrscht in diesen Wäldern, welche nur bisweilen durch das unheimliche Aechzen einer Eule oder das Pfuchzen der Eichhörnchen oder einen Wildruf unterbrochen wird. Singvögel gibt es gar nicht.',
"It isn't prettier than in Germany, but it's better. ... The sight is so poor and sad that people coming in, often with great hopes of the splendid land, burst into tears and won't be comforted. ... A desolate silence rules in these woods, broken only now and then by the eerie groan of an owl, the hissing of the squirrels or a wild call. There are no songbirds at all.")
lay=dict(indent=1) if raw[:300].count('\n')>=2 else {}
open(P,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,**lay)+('\n' if raw.endswith('\n') else ''))
# stories
P='src/old/page.html';s=open(P,encoding='utf-8').read();raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw)
def story(y,title,paras,small,docs,people):
    global s
    ids=re.findall(r'id="story-([^"]+)"',s);k=y
    while k in ids:k=y+chr(ord((k[4:] or '`')[-1])+1)
    art=f'<article id="story-{k}"><b>{y}</b><div><h3>{title}</h3>'+''.join(f'<p>{p}</p>' for p in paras)+f'<small>{small}</small></div></article>\n'
    pos=min(m.start() for m in re.finditer(r'<article id="story-(\d{4})',s) if int(m[1])>int(y));s=s[:pos]+art+s[pos:];app['story'][k]={'docs':docs}
    for p in people:F['ST'].setdefault(p,[]).append(int(k) if k.isdigit() else k)
    print(k,title)
story('1852','What they were told about Frankenlust',[
"In 1852, the year before the Arnolds and Gerhäusers sailed, Pastor Wilhelm Löhe's mission paper described the German settlements on the Saginaw River for readers at home in Bavaria. Our families may never have seen it. But it describes the place they came to, and it didn't flatter it.",
"Frankenlust had begun on July 4, 1848, when 17 people, most of them poor, moved onto the land behind their pastor while guns went off all around for Independence Day. By 1852 it had a little church where two streams met, three bridges, a ferry of its own and a doctor. Land cost $2.50 an acre. The road was bad, and the paper admitted that this was the unhealthiest of the settlements. Fever struck new arrivals from August to the middle of September.",
"One settler wrote that people often came in with great hopes and burst into tears. There was no road through the woods, only fallen trees and long swamps. It was silent except for an owl, the squirrels or some wild call, and there were no songbirds. The poorest village in Germany, he wrote, had palaces compared with this.",
"Yet most who came were glad they had. A worker could earn well and get land of his own. The settlers had a saying for it, the paper said, in their letters home: \"It isn't prettier than in Germany, but it's better.\"",
"Within a year Frankenlust had more than 60 families. Two of John Arnold's sisters had already settled there. Michael Kolb worked in the lumber mills until he could buy 11 acres of it."],
"Kirchliche Mittheilungen aus und über Nord-Amerika, 1852, nos. 9 and 11, and 1853, no. 8 (in German), Bavarian State Library; History of Bay County (1905), pages 680 and 681",
['1852-loehe-newsletter-frankenlust','1852-loehe-newsletter-tears-and-woods'],['32','33','68','70'])
story('1880','Counted twice',[
"On June 5, 1880, a census taker in West Bay City, Michigan, wrote down George Arnold, a farmer of 51, with his wife, three daughters and a son, John, 12. On June 24 another census taker, out in Monitor Township, wrote down George Arnoldt, a farmer of 50, with his wife, four daughters and two sons. The youngest was Michael, 13.",
"For a while they looked like two families. The names didn't match, and one of the two pages might have belonged to somebody else's George. The answer was in a book we already had. The county history of 1905 lists the children of John G. Arnold, and the six who grew up are the six in Monitor: Margaret, Barbara, George, Maria, Anna and John M.",
"So John in town and Michael on the farm are one boy, John Michael. Elisabeth in town is probably Barbara E., under her middle name. Her father was John George, and both census takers knew him as George.",
"He had land in both places, so either house could have answered the door. We can't say why nobody told the second man they had already been counted."],
"1880 census, West Bay City and Monitor Township, Bay County, Michigan; History of Bay County (1905), page 681",
['1880-06-24-census-monitor-arnold','1880-06-05-census-arnold-family','history-of-bay-county-1905-page-681'],['16','32','33'])
open(P,'w',encoding='utf-8').write(s)
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
save();edit('scripts/test.py',("g.locator('.st').count()==71","g.locator('.st').count()==73"))
