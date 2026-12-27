"The Naglers and Seusels of Pausa, joined to the tree. Read twice, the second time blind. Run once, December 27, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
r={str(p[0]):p for p in F['P']};G=F['GR'];K=iter(free_keys(8))
U=lambda g:'https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=%s#digitalisat'%g
N1,N2,N3,N4,N8=map(U,('7e558242-b956-4e45-96f5-e41dc4649065','3a14c52d-4b32-45d5-a0bf-b95ae2a2739c','5afc8ef9-61ad-443e-80ea-872c8f5c9362','572a560f-5e28-41ca-9341-48bbc7af7cf9','c7479b2f-01e0-454e-bf2f-6a8a09171868'))
P='Saxon State Archive, Dresden, 12613 Gerichtsbücher, GB AG Pausa ';W="The archive doesn't allow its pages to be shown without permission. The link opens the book."
a,b,c,d,e,f,g=[next(K) for _ in range(7)]
card(a,"Pausa town book no. 004: Rebecca and Catharina, Simon Nagler's daughters, 1657",P+'Nr. 004, folio 160','November 9, 1657',N4,["Rebecca was the wife of Mayor Wolfgang Hase, and Catharina was the wife of Jacob, a miller. The page calls them both \"daughters left by Mayor Simon Nagler.\"","The sisters had shared a pond, a meadow and a small field, never divided. They priced it at 50 gulden and offered to draw lots.","Jacob and Catharina thought better of it, and let Wolfgang have their half for 27 gulden.",W],['6156','6157','12314'])
card(b,"Pausa town book no. 008: the four daughters of Hans Georg Hase, 1694",P+'Nr. 008, folio 90','March 23, 1694',N8,["Anna Maria, Catharina, Anna Margaretha and Blandina were the children left by Hans Georg Hase, a citizen of Pausa.","They sold the land they had from their late grandfather, Mayor Wolfgang Hase, to Christian Ernst Seidel.","Their mother was still living. She isn't named.",W],['1539','3078','3079','6156'])
card(c,"Pausa town book no. 004: Maria, wife of Hans Zisch, 1659",P+'Nr. 004, scan 245','June 25, 1659',N4,["Maria, the wife of Hans Zisch, sold a strip of field she had from her father. The page doesn't name him.",W],['6152','6153'])
card(d,"Pausa town book no. 003: the heirs of Lorenz Nagler, 1615 and 1617",P+'Nr. 003, folios 164 to 171','April 1615 to 1617',N3,["In April 1615 Lorenz Nagler's heirs divided what their father and late mother had left. They were Johann, chaplain at the court of the elector's widow, Simon, and Rebecca, the wife of Matthes Frotzscher.","A second page has Johann selling two small plots to \"his brother Simon Nagler,\" and calls Lorenz their dear father.",W],['12314','24628','24629','12317','12316'])
card(e,"Pausa town book no. 002: the heirs of Mayor Hans Nagler, about 1608",P+'Nr. 002, folios 157 to 159','about 1608',N2,["Hans Nagler, once mayor of Pausa, had died. His heirs were Johann, pastor at Pausa, Georg, also a pastor, Lorenz, and two daughters, Margaretha and Katharina.","Johann took over the house for 150 gulden, the price their father had set while he lived.","The bills include cloth for the burial, a mourning band for Georg, beer at the division, and a maid's wages.",W],['24628','49256'])
card(f,"Pausa town book no. 001: Lorenz Nagler, son-in-law of Caspar Seusel, 1588",P+'Nr. 001, folio 293','1585 to 1588',N1,["Caspar Seusel sold his house on Easter Tuesday, 1585, to Lorenz Nagler, his son-in-law, for 65 gulden. By 1588 he had been paid.","The daughter isn't named. The surname is shortened on the page and could be read Seus.",W],['24628','24629','49258'])
card(g,"Pausa town book no. 001: Mayor Hans Seusel and his son Caspar, 1574",P+'Nr. 001, folio 10','1574',N1,["Mayor Hans Seusel traded a small field with \"Caspar Seusel, his son.\"","Caspar was a warden of the town's common chest that year.",W],['49258','98516'])
def add(i,*ks):
    x=F['E'].setdefault(i,[2,''])
    for k in ks:
        if k not in x[1]:x[1]+=k
def sub(i,x,y):
    assert r[i][4].count(x)==1,(i,x);r[i][4]=r[i][4].replace(x,y)
add('6157',a);add('6156',a,b);add('3078',b);add('1539',b);add('3079',b);add('12316',d)
for i,ks in(('12314',a+d),('24628',d+e+f),('24629',f)):add(i,*ks);F['E'][i][0]=3 if i!='24629' else 2
sub('6157',"The family tree says she was born a Nagler. The court books don't say so, but her husband had meadows from his late father-in-law, and the Naglers had land beside them.","She was a daughter of Mayor Simon Nagler. In 1657 she and her sister Catharina still owned a pond and a meadow together.")
r['12314'][4]="Father of Rebecca, and mayor of Pausa. He and his brother Johann, a court chaplain, and their sister Rebecca divided their parents' estate in 1615. He left at least two daughters, Rebecca and Catharina. The family tree gives his dates."
G['12314']=[4,"The Pausa town book of November 9, 1657 calls Rebecca, wife of Mayor Wolfgang Hase, a daughter left by Mayor Simon Nagler.",'']
sub('3078','Probably the father of Anna Margaretha.','Father of Anna Margaretha.')
G['3078']=[4,"The Pausa town book of March 23, 1694 names Anna Margaretha among the children Hans Georg Hase left, and Wolfgang Hase as their grandfather.",'']
sub('6156','He was probably mayor of Pausa for a time.','He was mayor of Pausa more than once, and signed the town book in 1657, 1659 and 1660.')
r['24628'][4]="Father of Simon. He lived at Pausa, and bought a house there from his father-in-law, Caspar Seusel, in 1585. His son Johann became a chaplain at the court of the elector's widow. His children divided what he left in April 1615."
G['24628']=[4,"In 1615 Simon is one of Lorenz Nagler's three heirs, and another page of the same book calls Lorenz the father of Simon's brother Johann.",'']
r['24629'][4]="Probably the mother of Simon. Lorenz Nagler married a daughter of Caspar Seusel by 1585. The page doesn't give her name. The family tree calls her Anna. Simon's mother had died by 1615."
G['24629']=[3,"In 1588 Lorenz Nagler is called Caspar Seusel's son-in-law. Simon was born that year, by the tree. But the daughter isn't named, and Lorenz could have married twice.","Simon Nagler's baptism at Pausa, about 1588, naming his mother."]
r['6153'][1]='';r['6153'][2]='Maria Hase'
sub('6153',"We don't know her first name. She was the daughter","Hans's wife was called Maria in 1659, when she sold a strip of field she had from her father. She was the daughter")
G['6153'][1]=G['6153'][1].split(' But he says')[0]+" But no page calls her Johann's mother."
add('6153',c)
person(49256,'','Hans Nagler','died by about 1608',"Father of Lorenz, and once mayor of Pausa. He left five children. Two of his sons, Johann and Georg, were pastors. His house stood in the town, and he had set its price himself, 150 gulden, while he was alive. Among the bills his children paid were cloth for the burial and beer when they divided the estate.",3,e,4,"The division of his estate, about 1608, lists Lorenz Nagler among his heirs and calls Hans their dear father.",'','Germany')
person(49258,'','Caspar Seusel','living 1588',"Father of Lorenz Nagler's wife. He was a councilman of Pausa, and in 1574 a warden of the town's common chest. In 1585 he sold his house to his son-in-law, Lorenz.",3,f+g,4,"In 1588 the Pausa town book calls Lorenz Nagler his son-in-law, three times.",'','Germany')
person(98516,'','Hans Seusel','living 1574',"Father of Caspar. He was mayor of Pausa in 1574, when he and Caspar traded fields.",3,g,4,"The Pausa town book of 1574 calls Caspar Seusel \"his son.\" We take him to be the Caspar who sold his house in 1585.",'','Germany')
person(12317,'','Rebecca Nagler','living 1615',"Perhaps the mother of Johann. She was a daughter of Lorenz Nagler, and in 1615 she was the wife of a Matthes Frotzscher in Pausa. If that is our Matthes, and she was his first wife, Tim comes down from Lorenz twice.",2,d,2,"Johann was from Matthes Frotzscher's first marriage, and was born about 1620 by the tree. In 1615 a Matthes Frotzscher was married to Rebecca Nagler. Nothing says he was the same Matthes, or that she was still living in 1620.","Hans Frotzscher's baptism at Pausa, October 20, 1620, naming his mother.",'Germany')
F['SAME'].update({'24634':'24628','24635':'24629'})
{str(p[0]):p for p in F['P']}['12316'][4]=[p for p in F['P'] if p[0]==12316][0][4].replace("We don't know his mother's name.","His mother may have been Rebecca Nagler.")
G['3072'][1]+=" In 1660 Simon was a miller, and Hans Undeutsch, the town miller, was his brother."
save()
