# Corrections and additions from the December 22, 2026 research round, applied to data/family.json
import json
D=json.load(open('data/family.json'));P={str(p[0]):p for p in D['P']+D['KP']}
def bio(k,t=None,name=None,dates=None):
    p=P[str(k)]
    if name:p[2]=name
    if dates is not None:p[3]=dates
    if t:p[4]=t
def drop(*ks):
    for k in ks:
        D['P']=[p for p in D['P'] if p[0]!=k]
        for t in('REC','E','FD','ST','DC','MP'):D[t].pop(str(k),None)
drop(1537,3074,304,707,1420,1421)
bio(1536,"Simon's father, going by the mill records. Caspar rented the town mill at Pausa, then bought the mill at Unterreichenau from his brother Simon by 1697. He sold it to his youngest son, Simon, in 1731, and died in December 1737. The family tree has his brother in this spot.",'Caspar Undeutsch','1662–1737')
P['1536'][1]=''
D['FD']['1536']=['Mar 8, 1662','Dec 1737']
bio(768,"A son of a miller at Unterreichenau. He's very likely the Simon who bought the family mill from his father, Caspar, on April 13, 1731.")
bio(3072,"A miller at Unterreichenau, named as the mill's owner in 1681 and 1683. A local historian gives his death as March 29, 1683.",dates='1623–1683')
bio(6144,"He ran a mill at Unterreichenau while his father was still alive, and in 1619 he split the family mill at Wallengrün with his younger brother, Thomas.")
bio(12288,"Miller at Wallengrün. He died early in 1619 without a will, leaving two sons and four married daughters.")
bio(24576,"The tree names him as Gallus's father, but that's doubtful. A 1583 tax list has a Jacob as Gallus's brother. The mill's owner from 1542 was a Jobst Undeutsch, who may be the real father.")
bio(48,None)
bio(49,"Friedrich's first wife, and probably Karl's mother. The tree has them marrying on July 5, 1874, thirteen months before Karl was born. By Friedrich's death in 1883 he had a second wife, Rosa, whose maiden name looks like Pilssarz.",'Pauline Auguste Schenke','born 1854')
D['FD']['49']=['Feb 1, 1854',''];D['E']['49']=[1,'t'];D['DC'].pop('49',None)
bio(68,"Father of Thomas. The 1870 census has him farming in Monitor Township with Kate and their son Thomas, and the 1905 history gives his birth year as 1821. The family tree had mixed him up with George Kolb, the West Bay City brewer.",'Michael Kolb','born about 1821')
bio(69,"Mother of Thomas. In 1880 she and Michael were living next door to him. The tree gives her maiden name as Reussing, but we haven't confirmed it.",'Kate Kolb','born about 1818')
for k in('68','69'):D['REC'].pop(k,None);D['FD'].pop(k,None)
bio(66,"Father of Anna Zill. He landed in New York on June 23, 1853, aged 46, on a ship called the Harburg. That was ten days after his future son-in-law, John G. Arnold.",'Johann Georg Friedrich Zill','1806–1887');D['FD']['66']=['about 1806','Oct 15, 1887']
bio(67,"Mother of Anna Zill. She crossed with her husband and four of their children in June 1853, aged 47.",'Anna Barbara Sturm')
bio(70,"Father of Maria Gerhaenser. He sailed on the bark Celle in 1853, aged 28, with his wife, Anna, and 16-year-old John. John G. Arnold was on the same ship.",'Georg Andreas Gerhäuser')
bio(71,"Mother of Maria Gerhaenser. She was 25 when she crossed on the bark Celle with her husband in 1853.")
bio(32,"Born in Bavaria, in Neuendettelsau by the tree's account. He sailed from Harburg on the bark Celle and landed in New York in June 1853, aged 24. He built up several farms around Bay City.")
bio(76,"Farmed half of a farm in Grünwald, Pomerania. A 1777 list has him there at 14 with his father, Erdmann. He married a Miss Lübke, his second wife, in 1805.",dates='1763–1837');D['FD']['76']=['about 1763','Jan 19, 1837']
bio(77,"Mother of August. A study of the church books has Christian marrying a Miss Lübke in 1805.")
bio(152,"Farmer in Grünwald, Pomerania. A 1777 list has him on farm number 24, with three children at home and his winter grain already sown.")
bio(153,"Named in the tree as Erdmann's wife. The tree also dates their marriage to 1783, when Christian was about 20, so she may not be his mother.")
bio(23,None);bio(88,"Father of William. A carpenter at Trelaver in St Dennis, Cornwall. He was baptized there on June 18, 1812. His first wife, Mary Varcoe, very probably died in 1838. He married Mary Ann Meager the next year and took the family to Ontario. The tree gives him a third wife there.")
bio(89,"Mother of William, by the tree's account. A farmer's daughter, she married Robert at St Columb Major on October 6, 1839. He signed the register, and she made her mark.")
bio(44,"Father of Ernest. The tree says he was born in St Dennis, Cornwall, on September 30, 1841. The family lived in Ontario before settling in Michigan in the early 1870s. The 1896 atlas shows his 40 acres in Merritt Township, and probably his portrait. His gravestone is in Pine Ridge Cemetery.")
bio(46,"Father of Emma. Born in West Prussia, by the tree's account. The 1896 atlas shows his 40 acres, with a house, in Merritt Township.")
bio(176,"Father of Robert. A yeoman of Menna, near St Dennis, Cornwall. He was baptized in 1786, married Ann Coad on July 27, 1811, and died on August 7, 1867.")
bio(352,"A yeoman of St Dennis. He was baptized there in 1761, the son of Isaac and Mary. His headstone still stands in the churchyard, with a verse on it by the hymn writer Isaac Watts. His 1819 will survives in the Cornwall archives.")
bio(353,"Mother of Robert, who was baptized in 1786. The tree gives her surname as Philips, but no marriage record backs that up.",'Mary Grigg','died 1798');D['FD'].pop('353',None)
bio(354,"He married Dorothy Thomas in 1770. The wedding was entered in two parish registers, his and hers.")
bio(355,"Two girls named Dorothy Thomas were baptized at St Columb Minor, in 1745 and 1748, both to a John and Mary. We don't know which one she was.",dates='1745–1790')
bio(704,"A yeoman of St Dennis, baptized in 1722. He married Mary Osborne there in 1756. His 1790 will survives in the Cornwall archives.")
bio(705,"Baptized at St Dennis in 1733, the daughter of Joseph and Honor. She married Isaac Grigg in 1756.",'Mary Osborne')
bio(710,"Father of Dorothy. Her baptism names him as John.",dates='');bio(711,"Mother of Dorothy. Her baptism names her as Mary. The tree says Elliot, but the wedding it relies on took place in London a month after a Dorothy was baptized in Cornwall.",'Mary Thomas','')
for k in('710','711'):D['REC'].pop(k,None);D['E'].pop(k,None)
bio(1408,"He married Temperance Coad at St Dennis in 1707. They're the earliest Griggs we've confirmed in the parish registers.")
bio(1409,"She married Robert Grigg at St Dennis in 1707. Two women named Temperance Grigg were buried there, in 1765 and 1775, so her death date isn't certain.")
bio(708,"He married Grace Bullon at St Stephen in Brannel, Cornwall, in 1737. The tree has copies of the register entries.")
bio(1416,"He married Mary Key at St Stephen in Brannel in 1707.")
for k in(2818,2832):bio(k,"He married Catherine Perkin at St Stephen in Brannel in 1673.")
for k in(2819,2833):bio(k,"She married Anthony Coad at St Stephen in Brannel in 1673.",'Catherine Perkin')
bio(14,"Father of Jossy, named in her obituary. A bank employee in Frankfurt. He married Hermine Marx on November 9, 1925, and died at home on Feldbergstraße in 1955.")
bio(15,"Mother of Jossy, named in her obituary. Friedrich's death record gives the date of their wedding, November 9, 1925.")
bio(30,"Father of Hermine. A merchant in Frankfurt, known as Jakob in army records. He signed his marriage record \"Jacob Marx.\" His 1915 photo shows him in German Army uniform. The army's casualty list says he died of illness. The date, December 1, 1916, comes from the tree.")
bio(31,"Mother of Hermine. She married Georg in Frankfurt on June 29, 1901. Their marriage record gives her birthday and both sets of parents.")
bio(60,"Father of Georg. An innkeeper in Frankfurt, according to his son's marriage record.");bio(61,"Mother of Georg, named in his marriage record.")
bio(62,"Father of Ernestine. A merchant in Frankfurt, according to her marriage record. By the tree's dates, he lived to 82.");bio(63,"Mother of Ernestine, named in her marriage record.")
bio(28,"Father of Friedrich, named in his death record.");bio(29,"Mother of Friedrich, named in his death record.")
bio(27,"Mother of Susanna. The New York passenger list has \"Terezia Boehm\" arriving from Bremen in 1923 with her daughter Zusanna. She's very probably the Theresa Boehm of Deutschkreutz, born 1874, who is buried at St. Stephen's in Hamilton, Ohio.",dates='1874–1962')
bio(4,"Born in Bay City, Michigan, on September 10, 1931. He played for Valparaiso's unbeaten 1950 football team, served in the Army, and became controller of Dow Pacific in Hong Kong.")
bio('k4',"Born September 18, 1933, and raised on the family farm in Husby, Sweden. An electrical engineer, he moved his family to Oregon in 1967 to work on high-voltage power lines, and became director of the Bonneville laboratories. He was elected to the National Academy of Engineering in 1989. He died on March 27, 2018.")
bio('k5',"Born in Sweden. She was married to Stig for 62 years, came to Oregon with him in 1967, and died on July 17, 2015. The family connects her generation with Gullspång. We don't have her maiden name yet.",'Britta Vivi-Ann Annestrand','died 2015');D['FD']['k5']=['','Jul 17, 2015']
# records that belong to other people
def cut(k,rx):
    import re
    if str(k) in D['REC']:
        D['REC'][str(k)]=[r for r in D['REC'][str(k)] if not re.search(rx,r[0]+' '+r[1])]
        if not D['REC'][str(k)]:del D['REC'][str(k)]
for k in(44,88,89):cut(k,'England|United Kingdom|Navy|UK|London|FreeBMD')
cut(23,'1910|1920|1930|1940|Hamburg|New York');cut(67,'Hamburg|1860|Baltimore');cut(66,'Baltimore|1860');cut(20,'1930|Baltimore|Hamburg|New York');cut(21,'Baltimore|1879');cut(257,'Select Births');cut(2819,'London');cut(2833,'London')
# sources
D['Q'].update({
'A':['Passenger list of the bark Celle, New York, June 13, 1853, list 549, lines 115–117 and 145','#docscelle'],
'Z':['Passenger list of the bark Harburg, New York, June 23, 1853, lines 88–93','https://archive.org/details/passengerlistsoo0128unix/page/n132/mode/1up'],
'K':['1870 U.S. census, Monitor Township, page 6','#docskolb'],
'N':['1880 U.S. census, Monitor Township','https://archive.org/details/10thcensus0571unit/page/n779/mode/1up'],
'S':['1870 U.S. census, Bangor Township','https://archive.org/details/populationschedu0662unit/page/n77/mode/1up'],
'C':['Cornwall OPC Database, transcripts of parish registers','https://www.cornwall-opc-database.org/'],
'H':['Marriage record of Georg Jacob Marx and Ernestine Krebs, Frankfurt, June 29, 1901, no. 1283','https://digitalisate-he.arcinsys.de/hstam/903/9615/00262.jpg'],
'D':['Death record of Friedrich Fischer, Frankfurt, January 1955, no. 76/I','https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=4334441&selectId=147981605'],
'T':['Tribute to Stig Annestrand, National Academy of Engineering','https://nap.nationalacademies.org/read/26492/chapter/4'],
'Y':['Kai Hering on the mills of Pausa, Erdachsenkurier, 2025 (in German)','https://epaper.wittich.de/frontend/catalogs/510257/1/pdf/complete.pdf'],
'X':['Kai Hering on the Wallengrün mill, Erdachsenkurier, 2025 (in German)','https://ol.wittich.de/titel/2902/ausgabe/8/2025/artikel/00000000000048975600-OL-2902-2025-32-8-0'],
'B':['Burgenland Bunch, burials in Ohio','https://the-burgenland-bunch.org/BH&R/homelinks/data/oh-names.htm'],
'G':['1777 list of the people of Grünwald, Pomerania','https://www.pommerscher-greif.de/wp-content/uploads/2023/08/glasenapp1777.pdf'],
'J':['Study of the farm owners of Grünwald, 1794–1858 (in German)','https://www.pommerscher-greif.de/wp-content/uploads/2023/08/Hofbesitzer_Gruenewald_1813.pdf'],
'V':['Valparaiso University 1950 football team, Hall of Fame','https://www.valpoathletics.com/athletics/hofmembers/1998-99/2930/1950-football-team-/'],
'U':['Merritt Township map in The County of Bay, Michigan (atlas, 1896)','https://archive.org/details/2911273.0001.001.umich.edu/page/n31/mode/1up'],
'F':['Portrait captioned "W. Griggs, Merritt" in the 1896 atlas','#docsgrigg']})
E=D['E']
E.update({'32':[3,'AgpbSt'],'33':[3,'gbSt'],'70':[3,'AR'],'71':[3,'AR'],'66':[3,'ZR'],'67':[3,'ZR'],'34':[3,'KNgpbt'],'68':[3,'KNg'],'69':[2,'KNt'],'30':[3,'Hvt'],'31':[3,'Ht'],'60':[3,'HR'],'61':[3,'HR'],'62':[3,'HR'],'63':[3,'HR'],'14':[3,'Djt'],'15':[3,'Djt'],'28':[3,'DR'],'29':[3,'DR'],
'88':[3,'CR'],'89':[3,'CR'],'176':[3,'CR'],'177':[3,'CR'],'352':[3,'CR'],'353':[2,'C'],'354':[2,'CR'],'355':[3,'CR'],'704':[3,'CR'],'705':[3,'CR'],'708':[3,'CR'],'709':[3,'CR'],'710':[2,'C'],'711':[2,'C'],'1408':[3,'C'],'1409':[2,'C'],'1410':[2,'C'],'1411':[2,'C'],'1416':[3,'C'],'1417':[3,'C'],'2818':[3,'C'],'2819':[3,'C'],'2832':[3,'C'],'2833':[3,'C'],
'76':[3,'GJR'],'77':[2,'JR'],'152':[3,'GJR'],'44':[2,'UFlzfR'],'46':[3,'UR'],'27':[2,'BR'],'13':[2,'wBt'],'4':[3,'ndV'],'1536':[2,'YIt'],'768':[2,'Yt'],'3072':[2,'YIt'],'6144':[2,'Xt'],'12288':[2,'Xt'],'24576':[1,'Xt'],'k4':[3,'Tsqx'],'k5':[3,'Tsqx']})
bad=[(k,c) for k,v in E.items() for c in v[1] if c not in D['Q']];assert not bad,bad
# links to stories, documents and maps
ST=D['ST']
for k in('1536','3072'):ST[k]=[1688,1731]
ST.update({'768':[1731],'6144':[1619],'12288':[1619],'24576':[1539,1619],'88':[1839,1819],'89':[1839],'68':[1852],'69':[1852],'66':[1853],'67':[1853],'152':[1777],'76':[1777],'44':[1896,1979],'60':[1916],'61':[1916],'62':[1916],'63':[1916],'14':[1916],'9':ST.get('9',[])})
D['ST']={k:v for k,v in ST.items() if v}
DC=D['DC'];DC['32']=['1853-06-13']+DC['32'];DC.update({'70':['1853-06-13'],'71':['1853-06-13'],'68':['1870-census'],'69':['1870-census'],'44':['1896-atlas-portrait-w-griggs']});DC['34']=['1870-census']+DC['34']
MP=D['MP'];
for k in list(MP):
    v=MP[k];o=[]
    for a,b in zip(v[::2],v[1::2]):
        if a[0]=='#':o+=[a,b]
    MP[k]=o
    if not o:del MP[k]
MP['1536']=['#map-weida',"See his mill on the map"];MP['3072']=['#map-weida','See the mill on the map'];MP['768']=['#map-weida','See his mill on the map'];MP['6144']=['#map-weida','See the mills on the map']
json.dump(D,open('data/family.json','w'),ensure_ascii=False,indent=1);print(len(D['P']),len(D['KP']),'people;',len(D['Q']),'sources')
