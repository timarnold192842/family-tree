"Gall's kin, 1619 to 1635: Thomas's marriage, Ursula Prager, Jacob's son Jobst. Run once, December 27, 2026."
import sys,json,re;sys.path.insert(0,'scripts')
from records import *
a,b=free_keys(2);FI=json.load(open('research/runs/2026-12-27-open-ends/muehltroff-2/finds.json'))
def url(t):
    for f in FI:
        if t in f.get('source','') and f.get('url','').startswith('http'):return f['url'].split(' ')[0]
    raise SystemExit('no url '+t)
PUB='Saxon State Archive, Dresden, 12613 Gerichtsbücher, GB AG Pausa Nr. ';N="The archive doesn't allow its pages to be shown without permission. The link opens the book."
card(a,'Mühltroff court book no. 064: the heirs of Ursula Undeutsch, 1630, and Thomas Undeutsch\'s family, 1635',PUB+'064','1630 to 1635',url('064'),["Adam Prager of Wallengrün and his wife, Ursula Undeutsch, had died without children. On March 6, 1630 the four children of the late Jacob Undeutsch of Borna asked for a share of her side: Jobst, Christoph, Maria and Catharina.","They said they were as closely related to Ursula by blood as Gall Undeutsch and Peter Lang were. Peter Lang was married to Gall's sister.","The answer was that nothing had been heard of them for 24 years, so they were thought to be dead, and that their father had sold his claim to Gall in 1614. They settled for 12 thalers each.","On September 2, 1630 Catharina Pöner is called the wife of Thomas Undeutsch \"the mute.\" By December 1635 he was dead, and guardians were named for his widow and three small children, Maria, Catharina and Hans.",N],['6144','12288','24576'])
card(b,'Mühltroff court book no. 061: Adam Prager and Ursula\'s will, and Gall Undeutsch\'s estate, 1619',PUB+'061','March and April 1619',url('061'),["On April 16, 1619 Adam Prager of Wallengrün was in his 80th year and had been married 50 years without children. He and Ursula left everything to each other, and then to his heirs and hers in equal shares. Their maid, Eva Nöltel, was to have 50 gulden and a cow.","When Gall Undeutsch died, his son Thomas, who couldn't hear or speak, got two guardians: Jacob Kemnitz of Thierbach and Paul Nagler of Wallengrün.","They tried to refuse. They said Thomas was bad-tempered, and that worse would come of it if he were put out of the mill. He had let that be understood by pointing and signs.","Gall's brother promised to help with a wedding of three tables, if Thomas should ever marry.","Gall's four sons-in-law were Hans Schimmel, Peter Lang, Christoph Hadlich and Hans Schuster.",N],['12288','6144','12289'])
F['GR']['12289'][1]=F['GR']['12289'][1].replace("one of the guardians for his daughters was a Jacob Kemnitz of Thierbach, which is what you'd expect of their mother's family.","one of the two guardians for his son Thomas was a Jacob Kemnitz of Thierbach, which is what you'd expect of a mother's brother.");assert "son Thomas" in F['GR']['12289'][1]
F['GR']['24576'][1]+=" In 1630 one of the sons of Gall's brother Jacob is called Jobst, which fits a grandfather of that name. It's a clue, not proof."
F['E']['24576'][1]+=a;F['E']['12288'][1]+=a+b;F['E']['12289'][1]+=b;F['E']['6144'][1]+=a
r=next(r for r in F['P'] if r[0]==12288);r[4]+=" Ursula Undeutsch, the wife of Adam Prager of Wallengrün, was probably his sister. She had no children, and in 1623 his son Gall and son-in-law Peter Lang bought the Pragers' farm."
P='src/old/page.html';s=open(P,encoding='utf-8').read();raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw)
def sw(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x);s=s.replace(x,y)
sw("and talked with his hands. He had married and was raising a family.","and talked with his hands. He wasn't married yet.")
sw("Thomas also got 200 gulden, two cows and a young ox. Our line runs through Gall.</p>","Thomas also got 200 gulden, two cows and a young ox. Our line runs through Gall.</p><p>The two men named as Thomas's guardians tried to get out of it. They told the court he was bad-tempered, and that worse would come of it if anyone put him out of the mill. He had made that clear himself, they said, by pointing and signs. His brother Gall promised that if he should ever marry, he'd help with a wedding of three tables. He did marry. By 1630 his wife was Catharina Pöner. He was dead by December 1635, and left her with Maria, Catharina and little Hans.</p>")
ids=re.findall(r'id="story-([^"]+)"',s);assert '1630' not in ids
art='<article id="story-1630"><b>1630</b><div><h3>We thought you were dead</h3>'+''.join(f'<p>{p}</p>' for p in(
"In 1619 Adam Prager, a farmer at Wallengrün, was in his 80th year. He and his wife, Ursula, had been married for 50 years. God hadn't given them children, he told the court, but had given them a good living. So they left everything to each other, and after that to his family and hers, half and half. Their maid, Eva, was to have 50 gulden and a cow.",
"By the end of 1623 they were both dead. Ursula had been born Undeutsch, and there were fourteen heirs on her side alone. Two of them bought the farm: Gall Undeutsch, Tim's ancestor, and Peter Lang, his sister's husband.",
"Six years later Jobst Undeutsch came to court, for himself, his brother Christoph and his sisters Maria and Catharina. Their father, Jacob, had left for Borna. They were as close to Ursula by blood as Gall and Peter were, he said, and they wanted their share.",
"Gall and Peter answered that nobody had heard a word from them in 24 years. They'd been taken for dead. Besides, their father had sold Gall his claim back in 1614, for a few gulden, and there was a paper to show it. The court had them make peace. The paper was cancelled, and each of the four got 12 thalers, partly at Easter the next year.",
"This matters to us for one more reason. We don't know for certain who the father of old Gall and his brother Jacob was. We think it was a Jobst. And here is Jacob, naming his son Jobst."))+"<small>Mühltroff court books nos. 061, 062 and 064 (in German), Saxon State Archive, Dresden. The archive doesn't allow the pages to be shown</small></div></article>\n"
pos=min(m.start() for m in re.finditer(r'<article id="story-(\d{4})',s) if int(m[1])>1630);s=s[:pos]+art+s[pos:];open(P,'w',encoding='utf-8').write(s);app['story']['1630']={'docs':[]}
for p in('6144','12288','24576'):F['ST'].setdefault(p,[]).append(1630)
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
save();edit('src/book.md',("could neither hear nor speak, and talked with his hands. He was married and raising a family.","could neither hear nor speak, and talked with his hands. He wasn't married yet, though he did marry later."))
edit('scripts/test.py',("g.locator('.st').count()==83","g.locator('.st').count()==84"))
