"What the claim check of January 1, 2027 found in the Karl baptism text. Run once, after apply1.py."
import sys;sys.path.insert(0,'scripts')
from records import *
from records import _j
P_,wp=_j('data/parishes.json')
KA=[k for k,v in F['Q'].items() if '1875, no. 50' in v[0]][0];KB=[k for k,v in F['Q'].items() if '1879, no. 75' in v[0]][0]
SRC='Church book of St. Andreas, Teltow, baptisms 1865 to 1894: 1875, no. 50, page 56 (Archion image 104)'
F['Q'][KA][0]=SRC
for s in S:
    if s['key']==KA:s['name']=SRC
SET="Karl's marriage record, before January 15, 1900, or his death record at Gotha, with his birth date or his parents."
F['GR']['48']=[3,"Teltow baptism book, 1875, no. 50: Carl Gustav Alexander Undeutsch, born August 10, 1875, son of Alexander Undeutsch, butcher. The journeyman locksmith in Erfurt in 1900 is entered under the same three first names, and nothing else ties the two: the Erfurt record gives no birth date or birthplace. That the butcher Alexander is Friedrich Ludwig Alexander rests on trade, town, and his son Hermann's records of 1880 and 1906.",SET]
F['GR']['49']=[3,"Teltow baptism book, 1875, no. 50 names the mother of Carl Gustav Alexander Undeutsch as Auguste, born Schenke. That this child is the Erfurt locksmith rests on his three first names. Her other first name, Pauline, and her birth date are from the online tree only.",SET]
for i,ks in (('24',KB+'c'),('49',KB)):
    for k in ks:
        if k not in F['E'][i][1]:F['E'][i][1]+=k
def note(i,t):
    for r in F['P']:
        if str(r[0])==i:r[4]=t;return
note('24',"Father of Wilhelm. A journeyman locksmith at Thalstraße 4 in Erfurt in January 1900, and in Gotha by 1923. He is very probably the Carl Gustav Alexander Undeutsch who was born on August 10, 1875, at half past twelve in the night, to parents living at Teltow, by Berlin, and baptized there on August 29. The three first names are the same, and that is all that ties the two records. That child's father, Alexander, was a butcher, and his mother was Auguste, born Schenke. By December 1879 the butcher had another wife, Rosalie, and another son, Hermann, so the two boys were half brothers. The child was not quite eight when his father died. Nothing we hold says who brought him up, or how he came to Erfurt.")
note('48',"Very probably the father of Karl. A master butcher, born in Berlin and living in Teltow, where the church book calls him Alexander. A Carl Gustav Alexander was baptized there in August 1875, the son of Alexander and Auguste, born Schenke. Hermann followed in December 1879, with Rosalie, born Pisarcz, as his mother. Friedrich's home in 1883 was Lindenstraße 38. He died at the Charité hospital in Berlin on July 17, 1883, aged 34. His death record names Rosa as his wife and no children.")
note('49',"Very probably Karl's mother. The Teltow baptism book of 1875 names the mother of Carl Gustav Alexander Undeutsch as Auguste, born Schenke, and calls the boy legitimate. By December 1879 her husband had a son with another wife, Rosalie. So by then Auguste had died or the marriage had ended. We haven't found which. Her other first name, Pauline, her birth on February 1, 1854, and the wedding on July 5, 1874 are from the family's online tree only.")
for r in R:
    f=r['file']
    if f=='1875-08-29-baptism-karl-undeutsch.jpg':
        r['source']=SRC
        r['text']="Carl Gustav Alexander Undeutsch was born on August 10, 1875, at half past twelve in the night, to parents living at Teltow, and baptized on August 29. His father was Alexander Undeutsch, a butcher. His mother was Auguste, born Schenke. The surname is underlined, as it is for every child on the page. In January 1900 a journeyman locksmith in Erfurt registered his own son. The clerk wrote him down as Karl Gustav Alexander Undeutsch, the same three first names, and he signed Karl Undeutsch. We take the two for one man."
        r['original']=r['original'].replace('Tag und Stunde der Geburt |','Tag und Stunde der Geburt in Buchstaben und Zahlen. Tag. Stunde. |')
        r['english']=r['english'].replace('Day and hour of birth |','Day and hour of birth, in letters and numbers. Day. Hour. |').replace('at half past twelve in the night | legitimate','at half past twelve, early in the morning [half an hour after midnight] | legitimate').replace('the same [minister as above]','the same [Pr. Fiedler, from the entry above]')
        r['unsure']="The godparents' surnames are small and faint: Faller, Ebel, Ruhle and Welle are our best reading. The minister is \"the same\" as in no. 49 above, baptized the same day. On the full page that reads Pr. Fiedler. The page says Alexander, not Friedrich: the church book calls the butcher Friedrich Ludwig Alexander Undeutsch of Teltow by his third name, and so does his son Hermann's marriage record. The column is where the mother lived, not where the child was born. It doesn't give Auguste's other first name or her age. That the Erfurt locksmith is this child rests on the three first names alone: no record we hold gives the locksmith's birth date, and the surname is not rare in Thuringia."
        for g in r['regions']:
            if g['label']=='The godparents':g.update(y=0.755,h=0.24,note='Five of them. The first reads Otto Faller; a man of that name stood for Hermann too in 1880.')
            if g['label']=='Karl':g['note']='Carl Gustav Alexander Undeutsch, born August 10 at half past twelve, early: half an hour after midnight. Legitimate.'
    if f=='1880-01-11-baptism-hermann-undeutsch.jpg':
        r['text']=r['text'].replace('Otto Faller was a godparent again.','Otto Faller, who seems to be the first godparent of 1875, stood again.').replace("So Karl and Hermann had one father and two mothers.","So the two boys in the Teltow book had one father and two mothers.")
        r['original']=r['original'].replace('2 Uhr Nachm.','2 Uhr Nchm.')
        r['english']=r['english'].replace('ditto [legitimate]','ditto [the entry above is not in our pictures; most likely legitimate]').replace('ditto [Teltow]','ditto [not in our pictures; the 1906 marriage says born at Teltow]').replace('ditto [the same minister]','ditto [not in our pictures]').replace('1. Wilhelm Bathe, 2. Julius Hitzig','1. Wilh. Bathe, 2. Jul. Hitzig')
        r['unsure']+=" That this is 1879, no. 75, on image 152 of the book rests on Tim's note made at the viewer."
    if f=='1906-07-28-marriage-hermann-undeutsch.jpg':
        r['title']="Karl's half brother gets married"
        r['text']=r['text'].replace("whom the Teltow baptism book of 1875 names as Karl's father too","whom the Teltow baptism book of 1875 names as the father of a Carl Gustav Alexander, very probably our Karl")
        a='Undeutsch, evangelischer Religion'
        if r['original'].count(a)==1:r['original']=r['original'].replace(a,'Undeutsch, der Persönlichkeit nach durch seine Geburts-Urkunde anerkannt, evangelischer Religion')
        else:print('1906 original: clause not added, pattern count',r['original'].count(a))
        r['unsure']+=" Only the groom's part of the first page is written out here. He was identified by his birth certificate. The bride's part and the second page, with the witnesses, are not."
for x in P_:
    if x['id']=='teltow':
        for y in x['people']:
            if y['source']==KA:
                if y['id'] in('24','49'):y['sure']='probable';y['note']=(y.get('note','')+' That this child is our Karl rests on his three first names.').strip()
                if y['id']=='48':y['note']='Karl, very probably ours.';y['sure']='probable'
        x['people'].append(dict(id='48',what='had a child baptized',date='1880-01-11',sure='proven',source=KB,note='Hermann.'))
save();wp(P_)
def rep(p,a,b):
    s=open(p,encoding='utf-8').read();assert s.count(a)==1,(p,s.count(a),a[:50]);open(p,'w',encoding='utf-8').write(s.replace(a,b))
rep('src/book.md',"It names no children. Karl's parents are in the Teltow baptism book, 1875, no. 50: Alexander Undeutsch, butcher, and Auguste, born Schenke.","It names no children. The Teltow baptism book, 1875, no. 50, has a Carl Gustav Alexander, son of Alexander Undeutsch, butcher, and Auguste, born Schenke. That this child is the Erfurt locksmith of 1900 rests on his three first names.")
rep('src/book.md',"His son [[24|Karl]], baptized at Teltow in August 1875, was not quite eight.","His son [[24|Karl]], very probably the boy baptized at Teltow in August 1875, was not quite eight.")
rep('src/old/page.html',"Karl, his son by his first wife, Auguste, was not quite eight, and Rosa's own boy, Hermann, was three. Karl grew up to be a metalworker","Karl, very probably his son by an earlier wife, Auguste, was not quite eight, and Rosa's own boy, Hermann, was three. Karl grew up to be a locksmith")
rep('src/old/page.html',"The Teltow baptism book of 1875 names her: Auguste, born Schenke. By December 1879 Karl's father had a son, Hermann, with a second wife, Rosalie. So Auguste very likely died between those years, but we haven't found her death or her wedding.","The Teltow baptism book of 1875 names the mother of a Carl Gustav Alexander Undeutsch, very probably our Karl: Auguste, born Schenke. By December 1879 the boy's father had a son, Hermann, with another wife, Rosalie. So Auguste had died, or the marriage had ended, between those years. We haven't found her death or her wedding.")
n='film-undeutsch/narration.yaml'
rep(n,'With three links that are only probable','With four links that are only probable')
rep(n,'has three links graded probable; the rest are proven','has four links graded probable; the rest are proven')
rep(n,'{id: c8, pause: 1.2, sure: shown,','{id: c8, pause: 1.2, sure: probable,')
rep(n,"It does not need to. Eight years earlier, in the church book at Teltow. Number fifty. Carl Gustav Alexander Undeutsch. The clerk underlined the surname. Born the tenth of August","Eight years earlier, in the church book at Teltow. Number fifty. Carl Gustav Alexander Undeutsch. Born the tenth of August")
rep(n,'{id: c8b, pause: 1.5, sure: shown,','{id: c8b, pause: 1.5, sure: probable,')
rep(n,"His father: Alexander Undeutsch, butcher. Friedrich went by his third name. His mother: Auguste, born Schenke. Not Rosa. By the end of eighteen seventy-nine the same butcher had a second son, with a second wife.","His father: Alexander Undeutsch, butcher. The church book calls Friedrich by his third name. His mother: Auguste, born Schenke. Not Rosa. By the end of eighteen seventy-nine the same butcher had another son, with another wife.")
rep(n,'''      - {id: c9, pause: 2.0, sure: shown, src: "Teltow baptisms, 1875, no. 50, set beside the 1883 death record",
         text: "So Karl was seven years old that July. We have not found what became of his mother."}''','''      - {id: c9, pause: 2.0, sure: probable, src: "Teltow baptisms, 1875, no. 50, set beside the 1883 death record and the Erfurt birth record of 1900. GR 48: probable",
         text: "That boy was seven years old that July. Twenty-four years on, a locksmith in Erfurt is written down under the same three first names. Nothing else ties the two. We take them for one man, and the line is dashed."}''')
rep(n,"What became of Auguste, Karl's mother. And who brought Karl up after eighteen eighty-three. The next record of him is in Erfurt, seventeen years later.","What became of Auguste. And who brought her son up after eighteen eighty-three. Karl's own marriage record, which we have not seen, should say where and when he was born.")
rep(n,'{id: e11, pause: 1.0, sure: shown, src: "Teltow baptisms, 1875, no. 50; Erfurt birth register, 1900, no. 108", text: "Karl, the locksmith, his son by Auguste. And Dorothea Marie."}','{id: e11, pause: 1.0, sure: probable, src: "Teltow baptisms, 1875, no. 50; Erfurt birth register, 1900, no. 108. GR 48: probable", text: "Karl, the locksmith. Probably his son, by Auguste. And Dorothea Marie."}')
rep('research/NOT-TO-SHOW.md','research/runs/2026-12-28-archion/view/\n','research/runs/2026-12-28-archion/view/\nresearch/runs/2027-01-01-karl-friedrich/archion/zip/\n')
p='family-tree-plan-2026-12-23.md'
rep(p,"- **Now proven:** Karl Undeutsch (24) was the son of Friedrich (48), the butcher the Teltow book calls Alexander, and of Auguste, born Schenke (49). Teltow baptisms, 1875, no. 50: born August 10, baptized August 29.","- **Now probable, up from possible:** Karl Undeutsch (24) as the son of Friedrich (48), the butcher the Teltow book calls Alexander, and of Auguste, born Schenke (49), up from unresolved. Teltow baptisms, 1875, no. 50: Carl Gustav Alexander, born August 10, baptized August 29. The claim check held it at probable, not proven: only the three first names tie that child to the Erfurt locksmith, and the surname is not rare in Thuringia.")
rep(p,"- The Undeutsch line from Wilhelm back to 1542 now has no link below probable.\n- One thing rests on the name alone: that the Erfurt locksmith of 1900 is this child. No record we hold gives the locksmith's birth date. His marriage record would.","- The Undeutsch line from Wilhelm back to 1542 now has no link below probable.\n- What would make it proven: Karl's marriage record (before January 15, 1900) or his death record at Gotha, with his birth date or parents.")
rep(p,"- Still open: Auguste's death and her wedding, and who brought Karl up.","- Still open: whether Auguste died or the marriage ended, her wedding, and who brought Karl up.")
rep('ancestry-research-instructions.md','**~~Karl Undeutsch (24) to Friedrich (48)~~ Done January 1, 2027:** Teltow baptisms, 1875, no. 50, names both parents. **Next on this line:**','**Karl Undeutsch (24) to Friedrich (48), January 1, 2027: now probable.** Teltow baptisms, 1875, no. 50, names both parents of a Carl Gustav Alexander. To prove he is the Erfurt locksmith, **next on this line:**')
rep('research/runs/2027-01-01-karl-friedrich/FOR-TIM.md','The link is now proven. Items 2 to 4 are still worth having','The link is now probable: only the three first names tie that child to the Erfurt locksmith. Item 2, Karl\'s marriage record, would make it proven. Items 3 and 4 are still worth having')
