"Fixes from claims-5, and page 148 (the start of the 1499 ruling). Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
P='research/runs/2026-12-26-proven-links/undeutsch/muehltroff-1857-pdf';D='research/runs/2026-12-28-overnight/1523/'
f='1523-03-ruling-muehltroff-millers.jpg'
i=[n for n,r in enumerate(R) if r['file']==f][0];old=R.pop(i)
j=[n for n,s in enumerate(S) if s.get('doc')==f[:-4]][0];k=S.pop(j)['key'];del F['Q'][k]
def sub(t,*prs):
    for a,b,n in prs:
        assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
    return t
o=old['original'];e=old['english']
o=sub(o,('dem guten hansen sack','dem gñten [genannten] hansen sack',1),('die guten hansen Sacks Menner','die gñten [genannten] hansen Sacks Menner',1),('die guten seyn menner','die gñten [genannten] seyn menner',1),('Innhabern des Sloszs','Innhãbern des Sloszs',1),
 ("[Page 149, upper part: the end of document V, 1499. It begins on page 148, which we don't have.]\nsassen","[Page 149]\nsassen",1))
e=sub(e,('to the good Hans Sack','to the said Hans Sack',1),('the good men of Hans Sack','the said men of Hans Sack',1),('his good men','his said men',1),('Dröswein','Drösswein',1),
 ("[Page 149, upper part: the end of document V, 1499. It begins on page 148, which we don't have.]\n... settled in","[Page 149]\nsettled in",1))
o=open(D+'p148-original.txt',encoding='utf-8').read().strip()+'\n\n'+o
e=sub(open(D+'p148-english.txt',encoding='utf-8').read().strip(),(" [the sentence goes on overleaf] ...","",1))+'\n\n'+e
record(k,f[:-4],'1523','What a miller owed the lord of the castle','Book',
 "These two rulings say what people around Mühltroff owed the Sack family, who held the castle. The first is from 1499. Hans Sack wanted a tax for his daughters' dowries, by old custom. The villagers said they'd only ever paid it out of good will, because he asked nicely. The dukes of Saxony had them pay once more: 400 gulden for two daughters who were already married, and 200 when Eufemia married. After that, never again. Between them they were also to pay 50 gulden a year on top of their rents. Wallengrün is on the list of villages. The second is from March 1523. Each miller had to patch the Sacks' old buildings, work up to 14 days on a new one, with food and drink, and saw nine logs a year. Jobst Undeutsch had the mill at Wallengrün by 1542. No Undeutsch is named here.",
 old['people'],old['place'],'Carl Hermann Richter, Die Herrschaft Mühltroff und ihre Besitzer, Leipzig, 1857, pages 148 to 152 (in German)','https://archive.org/details/bub_gb_QHwAAAAAcAAJ_2/page/n166',
 [(D+'muehltroff-1857-p148.jpg',.08,.34,.92,.93)]+[(P+f'{n}.jpg',.08,a,.92,b) for n,a,b in((168,.06,.93),(169,.06,.94),(170,.06,.94),(171,.06,.45))],
 [('A friendly request','The villagers had paid only "out of good free will."',0,.13,.523,.92,.583),('Wallengrün, 1499','One of the villages that had to pay, as "Walgengrun."',1,.1,.117,.88,.146),('Dowries for two daughters','400 gulden, in 1500 and 1501.',1,.1,.287,.88,.365),('Labor money at Wallengrün','The lords may go on taking money there.',2,.13,.47,.92,.617),('The millers','Repairs, up to 14 days of building work, and the grain toll.',3,.1,.772,.88,.918),('Nine logs a year','For the lord, without refusing.',4,.13,.097,.92,.128)],
 original=o,english=e,unsure=old['unsure'],licence=old['licence'],publisher='Internet Archive',width=1500)
rec={r['file'][:-4]:r for r in R}
rec['1850-census-abbeville-james-yarborough']['title']='Probably the two granddaughters, with their father'
rec['1898-map-hedemora-annestrand-farms']['title']='Four family farms on one map'
F['GR']['84'][2]="Michael's baptism, naming his parents. The online tree dates it April 14, 1826. Try the Gollub book first, then Groß Leistenau, where the tree says he was born."
for r in F['P']:
    if r[0]==84:r[4]=sub(r[4],("but no record we've seen says so.","but no record we've seen says so. The tree has Michael born in another parish, Groß Leistenau.",1))
save()
edit('data/land.json',("Hermann Krebs, probably Hermine's grandfather, had lived at number 57, and a widow named Ernestine Marx, probably her mother, at 58.","Hermann Krebs had lived at number 57, and a widow named Ernestine Marx at 58. By the family's online tree they were Hermine's grandfather and mother."))
h=open('src/old/page.html',encoding='utf-8').read();a=h.index('<article id="story-1523">');b=h.index('</article>',a)+10
s='''<article id="story-1523"><b>1523</b><div><h3>Nine logs a year</h3><p>Hans Sack held the castle at Mühltroff, and he had daughters to marry. By old custom, he said, his people owed him a tax for their dowries. The villagers said there was no such law. They'd paid it before "out of good free will, on a friendly request."</p><p>It went on for years. In 1499 the dukes of Saxony settled it. The town and the villages, Wallengrün among them, would find 400 gulden for two daughters who were already married, and 200 more when Eufemia found a husband. After that nobody could ever ask again. But they were to pay 50 gulden a year between them, for good, on top of their rents.</p><p>In 1522 there was a new quarrel. The villagers said Hans and Caspar Sack had two sheep farms where their father had one, and that their own cattle were going short. In March 1523 Duke Johannes ruled on that, and on nearly everything else. Each brother could keep 500 sheep over the winter, and no more. In snow they could call a man out to hunt once a week at most. If he'd worked for them that day, they couldn't have him out after hares at night. They could go on asking for a bushel of oats when somebody died. But nothing was to be taken for an old father or grandmother who'd been living in the house "for the sake of God and Christian kindness."</p><p>The millers got a paragraph of their own. They had to patch the Sacks' old buildings. When a new one went up, each of them owed up to 14 days' work on it, and the Sacks had to feed him. If the Sacks had a fire, the millers had to help rebuild. And every year each one had to saw nine logs for his lord, and no more.</p><p>Wallengrün wasn't one of the villages in court that time, so we can't say these rules reached a mill there. But by 1542 it had one, and the miller was Jobst Undeutsch. He was probably Gall's father.</p><small>Carl Hermann Richter, <a href="https://archive.org/details/bub_gb_QHwAAAAAcAAJ_2/page/n166"><i>Die Herrschaft Mühltroff und ihre Besitzer</i></a>, 1857 (in German), which prints both rulings. <a href="https://ol.wittich.de/titel/2902/ausgabe/8/2025/artikel/00000000000048975600-OL-2902-2025-32-8-0">Kai Hering in the <i>Erdachsenkurier</i></a>, 2025, for the mill in 1542</small></div></article>'''
h=h[:a]+s+h[b:]
c=h.index('<article id="story-1860">');t=h[c:h.index('</article>',c)];assert t.count('</small>')==1
h=h.replace(t,t.replace('</small>','. The 1850 census of Abbeville District, South Carolina</small>'));open('src/old/page.html','w',encoding='utf-8').write(h);print(t[-900:])
edit('src/book.md',("In 1551 it was worth 90 schock groschen.","In 1551 the mill was put at 90 schock groschen."),("1857, pages 151 and 152 (in German).","1857, pages 149, 151 and 152 (in German)."),("says what millers owed the lords","says some of what millers owed the lords"))
