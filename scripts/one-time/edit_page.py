# One-time: turn the old single page into src/page.html (template) with live maps and the new stories
import re
t=open('/home/claude/site/out/index.html').read()
def r(a,b,c=1):
    global t
    assert t.count(a)==c,(t.count(a),a[:90]);t=t.replace(a,b)
def art(y,html):
    global t
    m=re.search(r'<article id="story-%s">.*?</article>\n'%y,t,re.S);assert m,y;old=m[0];t=t.replace(old,html(old) if callable(html) else html);return old
def before(y,html):
    global t
    i=t.index(f'<article id="story-{y}">');t=t[:i]+html+t[i:]
# --- tables now come from data.js
for k in('P','Q','KP','REC','E','DC','MP','TX','WK','ST'):
    i=t.index(f'\nconst {k}=')+1
    if k in('P','KP'): j=t.index(']];',i)+3
    elif k=='WK': j=t.index(']];',i)+3
    elif k=='TX': j=t.index('\n',i)
    else: j=t.index('};',i)+2
    t=t[:i]+t[j:]
i=t.index('const FD={');t=t[:i]+t[t.index('};',i)+2:]
i=t.index("const ev=n=>");t=t[:i]+"const{P,KP,Q,REC,E,FD,ST,DC,MP,WK,TX}=window.FAMILY;\n"+t[i:]
i=t.index('// n: Ahnentafel number');t=t[:i]+t[t.index('\n',i)+1:]
# --- maps in stories become live
def live(m):
    k=m[1];return f'<figure class="mp" id="map-{k}"><div class="mini" data-map="{k}" role="group" aria-label="{m[2]}"></div>'
t,n=re.subn(r'<figure class="mp" id="map-([\w-]+)"><button type="button" data-big="[^"]*" aria-label="Enlarge the map"><img src="[^"]*" alt="([^"]*)" loading="lazy"></button>',live,t);print('live story maps',n)
t=re.sub(r"document\.getElementById\('stories'\)\.addEventListener\('click',e=>\{const b=e\.target\.closest\('\[data-big\]'\).*?\n",'',t)
# --- stories
r('<h2>Fifteen stories that led here</h2>','<h2>The stories that led here</h2>')
W='https://www.muelsengrund.de/genealogie/Mueller%20und%20Muellerssoehne/u.htm';HX='https://ol.wittich.de/titel/2902/ausgabe/8/2025/artikel/00000000000048975600-OL-2902-2025-32-8-0';HY='https://epaper.wittich.de/frontend/catalogs/510257/1/pdf/complete.pdf'
before('1688',f'''<article id="story-1619"><b>1619</b><div><h3>Half a mill each</h3><p>When the miller Gall Undeutsch died at Wallengrün early in 1619, he left no will and two sons. The elder, also named Gall, already ran a mill nearby at Unterreichenau. The younger, Thomas, couldn't hear or speak, and talked with his hands. He had married and was raising a family.</p><p>Gall offered to buy the family mill. Thomas claimed it as the youngest son. The local lord doubted that Thomas could manage alone, so the family split it down the middle, half a mill each. Thomas also got 200 gulden, two cows and a young ox. Our line runs through Gall.</p><small><a href="{HX}">Kai Hering in the <i>Erdachsenkurier</i></a>, the Pausa town paper, 2025, from court records in Dresden (in German). <a href="#map-weida">See Wallengrün on the map</a></small></div></article>
''')
def s1688(o):
    a=o.index('<p>');b=o.index('<div class="mps');o=o[:a]+'''<p>In 1683 three men with our surname each owned a watermill near the source of the little Weida river: Hanns at Oberreichenau, and Caspar and Simon at Unterreichenau. By 1688 Simon's mill had passed to his son, another Simon, who married Michel Müller's daughter at nearby Bernsgrün that November.</p><p>That younger Simon had a brother, Caspar, who rented the town mill in Pausa. By 1697 Simon had sold him the family mill for 600 gulden. The mill records point to Caspar as our ancestor, though the family tree has Simon. Theirs is a family of millers from before 1583 into the 1800s.</p>'''+o[b:]
    o=o.replace('Still on the map, and probably Simon\'s mill. The old index calls it the Zotzmühle or "Zoths Mühle."','The family mill. It has been called the Zotzmühle and the Zobsmühle, and today it\'s the <a href="https://burgstein.de/schlottenmuehle-unterreichenau.html">Schlottenmühle</a>.').replace('<li><b>Bernsgrün.</b>','<li><b>Wallengrün.</b> The mill that Gall and Thomas split in 1619. <a href="https://www.google.com/maps/search/?api=1&amp;query=50.5984,11.9843">Open in Google Maps</a></li><li><b>Bernsgrün.</b>').replace("Simon married Michel Müller's daughter here, about 3 miles from his mill.","The younger Simon married here in 1688, about 3 miles from the mill.").replace('from church books;',f'from church books; <a href="{HY}">Kai Hering in the <i>Erdachsenkurier</i></a>, March 2025 (in German);')
    return o
art('1688',s1688)
before('1754',f'''<article id="story-1731"><b>1731</b><div><h3>Two new shirts a year</h3><p>On April 13, 1731, Caspar Undeutsch, nearly 70, sold the mill at Unterreichenau to his youngest son, Simon. The price was 780 gulden, but only 80 changed hands. The rest was Simon's own inheritance and money left in the mill for the other children.</p><p>Caspar kept a few things for himself. Every year his son owed him two new shirts. And he could fish in the millrace as much as he liked, whenever he liked.</p><p>He died in December 1737. The children fell out over the money, and a court had to settle it.</p><small><a href="{HY}">Kai Hering in the <i>Erdachsenkurier</i></a>, March 2025 (in German). Our Simon was born in 1707. The article doesn't give the buyer's birth year, so the match is very likely but not proven.</small></div></article>
''')
before('1819','''<article id="story-1777"><b>1777</b><div><h3>Farm number 24</h3><p>In 1777 someone wrote down every household in Grünwald, a village in Pomerania that's now in Poland. On farm number 24 was Erdmann Pommerening, who worked half a farm for the local lord. He had three children at home: Christian, 14, Hans Jürgen, 7, and Maria Elisabeth, 15. Even his grain was counted, with the winter crop already in the ground.</p><p>Later, probably in 1813, someone wrote Christian's name beside the farm. The boy on the list had become the farmer. His son August emigrated to Michigan, where he died at 89, and August's daughter Matilda married Herman Draves.</p><small><a href="https://www.pommerscher-greif.de/wp-content/uploads/2023/08/glasenapp1777.pdf">The 1777 list</a>, page 9, and <a href="https://www.pommerscher-greif.de/wp-content/uploads/2023/08/Hofbesitzer_Gruenewald_1813.pdf">a study of the farm owners</a>, both from the Pomeranian genealogy society (in German)</small></div></article>
''')
def s1819(o):
    o=o.replace('<p>The first line probably says "repine," an old word for complain. The carver signed his work "W.G., St Stephens."</p>','<p>It\'s a hymn. Isaac Watts published "A Happy Resurrection" in the early 1700s, and even the "cheerful gasp" is his. His first line begins "No, I\'ll repine at death no more." Repine is an old word for complain. The carver signed his work "W.G., St Stephens."</p>')
    return o.replace('We added the line breaks.','We added the line breaks. <a href="https://ccel.org/ccel/watts/psalmshymns.II.102.html">Watts\'s hymn</a>')
art('1819',s1819)
before('1853','''<article id="story-1839"><b>1839</b><div><h3>The carpenter of Trelaver</h3><p>Robert Grigg was a carpenter at Trelaver, in St Dennis. He married Mary Varcoe there in May 1835. Three years later a Mary Grigg of Trelaver was buried, aged 28. She was very probably his wife.</p><p>On October 6, 1839, Robert married again. The register calls him a widower. He signed his name, and his bride, Mary Ann Meager, a farmer's daughter, made her mark. Their daughter was baptized a year later. By the early 1850s, the tree has them in Ontario.</p><small><a href="https://www.cornwall-opc-database.org/">Cornwall OPC Database</a>, volunteer transcripts of the parish registers of St Dennis and St Columb Major. <a href="#map-st-dennis">See St Dennis on the map</a></small></div></article>
''')
def s1853(o):
    a=o.index('<p><strong>Someone else');b=o.index('<div class="mps')
    return o[:a]+'''<p><strong>Someone else was on that ship.</strong> John crossed on the <i>Celle</i>, a sailing ship from Harburg, beside Hamburg. The passenger list was sworn in New York on June 13, 1853. On the same sheet, 30 names above him, are Andreas and Anna Gerhäuser. Their daughter married Thomas Kolb, and in 1890 <i>her</i> daughter married John's son. The two families had crossed the ocean together 37 years earlier.</p><p>Ten days behind them came another ship, the <i>Harburg</i>. On board were Friedrich and Anna Barbara Zill. By that October, their daughter Anna was John's wife.</p>'''+o[b:].replace('<a href="#docs">See the page</a></small>','<a href="#docs">See the page</a>. Passenger lists from the National Archives, scanned by the Internet Archive: <a href="#docscelle">the <i>Celle</i></a> and <a href="https://archive.org/details/passengerlistsoo0128unix/page/n132/mode/1up">the <i>Harburg</i></a></small>')
art('1853',s1853)
art('1852',lambda o:o.replace("We aren't sure of his first name yet. ","The 1870 census gives us his name: <strong>Michael Kolb</strong>, a farmer in Monitor Township, with his wife, Kate, and their son Thomas, 24. ").replace('<a href="#docs">See the page</a></small>','<a href="#docs">See the page</a>. 1870 census, Monitor Township. <a href="#docskolb">See the census</a></small>'))
before('1916','''<article id="story-1896"><b>1896</b><div><h3>A face for William Grigg?</h3><p>The 1896 county atlas has a page of portraits headed "Representative Citizens of Bay County." One is a man with a full beard, captioned "W. Griggs, Merritt." The map of Merritt Township in the same book shows only one W. Grigg: William, with 40 acres in section 3.</p><p>William was 54 that year. He was born in Cornwall and brought up in Ontario, and he was the father of Ernest, who lived past 100. It's probably him, but we'd love a family photo to compare.</p><small><i>The County of Bay, Michigan</i> (1896), <a href="https://archive.org/details/2911273.0001.001.umich.edu/page/n102/mode/1up">portrait page</a> and <a href="https://archive.org/details/2911273.0001.001.umich.edu/page/n31/mode/1up">Merritt map</a>. <a href="#docsgrigg">See the portrait</a></small></div></article>
''')
art('1916',lambda o:o.replace('<p>Georg Jacob Marx was photographed','<p>Georg Marx was an innkeeper\'s son who became a merchant in Frankfurt. In June 1901 he married Ernestine Krebs, a merchant\'s daughter. He signed the register "Jacob Marx," the name the army would use for him later.</p><p>He was photographed').replace('and the family\'s online tree.','and the family\'s online tree. <a href="https://digitalisate-he.arcinsys.de/hstam/903/9615/00262.jpg">Marriage record</a>, 1901, no. 1283, Hessian State Archives.'))
art('1923',lambda o:o.replace('a small Austrian town near the Hungarian border.</p>','a small Austrian town near the Hungarian border.</p><p>That may be why it was Hamilton. At least 28 people from little Deutschkreutz are buried in one Hamilton churchyard, St. Stephen\'s, the earliest in 1913. One is Theresa Boehm, born in 1874, the same age as Susanna\'s mother. Someone from home had been there for years.</p>').replace('See both records</a>.','See both records</a>. Burials: <a href="https://the-burgenland-bunch.org/BH&amp;R/homelinks/data/oh-names.htm">Burgenland Bunch</a>.'))
art('1953',lambda o:o.replace("Norman Arnold went to Valparaiso University on a football scholarship, graduated in 1953","Norman Arnold went to Valparaiso University on a football scholarship. In 1950 his team went unbeaten through the regular season and earned a trip to the Cigar Bowl in Tampa. The whole team is now in the university's Hall of Fame. He graduated in 1953").replace("obituary</a>, 2014","obituary</a>, 2014; <a href=\"https://www.valpoathletics.com/athletics/hofmembers/1998-99/2930/1950-football-team-/\">Valparaiso's 1950 football team</a>"))
art('1967',lambda o:o.replace("He was later elected to the National Academy of Engineering.</p>","In 1977 he became director of Bonneville's laboratories, and in 1989 he was elected to the National Academy of Engineering.</p>").replace("obituary</a>, 2018;","obituary</a>, 2018; <a href=\"https://nap.nationalacademies.org/read/26492/chapter/4\">National Academy of Engineering tribute</a>;"))
art('1979',lambda o:o.replace("William Grigg was born here in 1841, by the tree's account. Menna, where his grandparents lived, is in the same parish.","The Griggs are in the parish registers here from 1707. William was born in 1841, by the tree's account.").replace('</li></ol>','</li><li><b>Menna.</b> William\'s grandparents farmed near here. The exact spot of their farm is uncertain. <a href="https://www.google.com/maps/search/?api=1&amp;query=50.3547,-4.9315">Open in Google Maps</a></li></ol>',1))
# --- the maps section: the atlas, then the farms
i=t.index('<style>\n#maps{');j=t.index('<section class="band" id="maps">');k=t.index('<div class="two"><div><h3>Neighbors in 1896</h3>');e=t.index('<div class="two"><div class="sea"><svg id="ger"');z=t.index('</div></section>',e)
ma=t[i:j];farm=t[k:e]
g=t[e:z];tail=g[g.index("Borders are today's.</p></div></div>")+len("Borders are today's.</p></div></div>"):]
farm=re.sub(r'<div id="cmp".*?</label><input type="range" id="cs"[^>]*>','<div id="farmbox" role="group" aria-label="The Arnold and Kolb farms in 1896 and today"></div>',farm,flags=re.S);assert 'farmbox' in farm
farm=farm.replace('Drag the slider to uncover the 1896 map over the same ground today.','Drag the handle to slide between 1896 and today. Zoom in to look closer.')
atlas='''<section id="atlas"><div class="hd"><h2>Five hundred years on the map</h2><p>Press play to watch the family move from mill valleys and farm villages to Michigan, Ohio and Oregon. Tap a circle to see who was there. Colors show the branches of the family.</p></div>
<div id="tours" role="group" aria-label="Places to visit on the map"></div>
<div id="amap" role="group" aria-label="Map of where the family lived"><div id="say" aria-live="polite"></div></div>
<div id="time"><button type="button" id="play">Play</button><span id="yr">1853</span><div id="tl"><svg id="tlg" preserveAspectRatio="none" aria-hidden="true"></svg><input type="range" id="yin" aria-label="Year"></div><p id="akey"></p></div>
</section>
'''
ma=re.sub(r'#cmp[^\n]*\n','',ma)
t=t[:i]+atlas+ma+'<section class="band" id="maps"><div class="in"><h2>The farms at Bay City</h2>\n'+farm+tail.replace('Outline maps:','Coastlines and borders:').replace('Aerial photo and street map: USGS','Sea floor and relief: <a href="https://www.gebco.net/">GEBCO</a>, tinted by us. Aerial photo and U.S. maps: USGS').replace('with our pins added','toned to match the page, with our pins added')+t[z:]
t=t.replace('Modern maps of Germany, Sweden and England:','Detailed maps of Europe and Ontario:')
# old journey code
i=t.index("const J={");i2=t.index("const A=document.getElementById('atl')",i);i3=t.index('\n',t.index("JB.",i2));
print(repr(t[i2:i3][-200:]))
t=t[:i]+t[i3+1:]
r("else{jo(d.map==='f1'?'f':d.map);go(document.getElementById('maps'))}","else window.followLife(d.map)")
r("${mp.filter((_,i)=>i%2===0).map((j,i)=>`<button type=\"button\" data-map=\"${j}\">${mp[i*2+1]}</button>`).join('')}","${mp.filter((_,i)=>i%2===0).map((j,i)=>`<button type=\"button\" data-map=\"${j}\">${mp[i*2+1]}</button>`).join('')}${window.hasLife?.(String(n))>1?`<button type=\"button\" data-map=\"${n}\">Follow ${fem?'her':'his'} life on the map</button>`:''}")
r("const home=()=>","window.openPerson=k=>{pick(isNaN(k)?k:+k);go(S)};\nconst home=()=>")
i=t.index("const CM=document.getElementById('cmp')");j=t.index("const D=document.getElementById('big')");t=t[:i]+t[j:]
# --- documents
def doc(after,html):
    global t
    i=t.index(after);i=t.index('</button>\n',i)+10;t=t[:i]+html+t[i:]
doc('1896-atlas-portrait-john-arnold','<button type="button" id="docsgrigg"><img src="documents/1896-atlas-portrait-w-griggs-merritt.jpg" alt="Printed portrait of a bearded man captioned W. Griggs, Merritt"><span><b>Portrait, 1896.</b> "W. Griggs, Merritt," from the same atlas. Probably William M. Grigg, who was 54.</span></button>\n<button type="button" id="docscelle"><img src="documents/1853-06-13-bark-celle-arnold-gerhaeuser-closeup.jpg" alt="Handwritten passenger list with Andreas and Anna Gerhäuser on lines 115 and 116 and Georg Arnold on line 145"><span><b>Passenger list of the <i>Celle</i>, June 13, 1853.</b> Andreas and Anna Gerhäuser are on lines 115 and 116, and Georg Arnold, 24, is on line 145. The whole sheet is in the documents folder.</span></button>\n<button type="button" id="docskolb"><img src="documents/1870-census-monitor-michael-kolb-closeup.jpg" alt="Handwritten 1870 census lines for Michael, Kate, Thomas and Mary Kolb"><span><b>1870 census, Monitor Township.</b> Michael Kolb, a farmer, with Kate, Thomas, 24, and Mary, 17. The scan is faint. Mary is probably Thomas\'s new wife, Maria.</span></button>\n')
# --- questions
def q(h,html):
    global t
    m=re.search(r'<li><h3>'+re.escape(h)+r'</h3>.*?</li>\n',t,re.S);assert m,h;t=t.replace(m[0],html)
q('Who was Grandfather Kolb?','');q('Who was Rosa?',"<li><h3>Who was Karl's mother?</h3><p>The tree has Friedrich Undeutsch marrying Pauline Auguste Schenke in July 1874, thirteen months before Karl was born. But when Friedrich died in 1883, his wife was Rosa. Karl's 1875 birth record from Teltow should name his mother.</p></li>\n<li><h3>Who were William Grigg's parents?</h3><p>The tree says Robert and Mary Ann, but we couldn't find his baptism in Cornwall. His English birth certificate, from late 1841, would settle it.</p></li>\n<li><h3>Is Gottlob of Schkölen our Johann Gottlob?</h3><p>This is the weakest link in the Undeutsch line. A miller named Gottlob died at Schkölen before 1848. The tree says he's the Johann Gottlob born near Pausa in 1781, but no record we've seen connects them.</p></li>\n")
q('Why Hamilton, Ohio?',"<li><h3>Who was waiting in Hamilton, Ohio?</h3><p>Wilhelm named Hamilton as his destination before he left Germany. We now know many families from Susanna's home town had settled there. But Wilhelm came from Erfurt, so how did he know about it?</p></li>\n")
r('<li><b>The home villages.</b>','<li><b>Grandfather Kolb.</b> The tree had mixed up Thomas\'s father with a brewer of the same surname. The 1870 census shows he was Michael, a farmer.</li>\n<li><b>The home villages.</b>')
r("<h3>Questions Kevin's tree has answered</h3>","<h3>Questions we've answered</h3>")
r("We stopped each line where the dates or places stopped making sense.","We stopped each line where the dates or places stopped making sense, and we removed records that belong to other people with the same name.")
# --- libraries
r('</style></head><body>','</style><link rel="stylesheet" href="atlas.css"></head><body>')
i=t.rindex('<script>');t=t[:i]+'<script src="data.js"></script><script src="leaflet.js"></script><script src="atlas-data.js"></script><script src="atlas.js"></script>\n'+t[i:]
m=re.search(r'<meta name="claude:search" content="[^"]*">',t);t=t.replace(m[0],'<meta name="claude:search" content="A family history page for the Arnold and Undeutsch family. Tap a segment of a tree-ring chart to read about each ancestor, play 500 years of family movement on an interactive map with a time slider, and read family stories, original records, open questions and sources. Pine green with honey-coloured wood. Also known as a genealogy site, pedigree, fan chart or family atlas.">')
open('src/page.html','w').write(t);print(len(t)//1024,'KB')
