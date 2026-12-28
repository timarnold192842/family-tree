"Fixes from the fourth claim check (claims-4.md). Run once."
import sys,json;sys.path.insert(0,'scripts')
from records import *
rec={r['file'][:-4]:r for r in R};byk={s['key']:s for s in S}
def rep(f,a,b,q='text'):
    r=rec[f];assert r[q].count(a)==1,(f,a[:60],r[q].count(a));r[q]=r[q].replace(a,b)
def note(i,a,b):
    for r in F['P']:
        if str(r[0])==i:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b);return
    raise SystemExit(i)
def fact(key,a,b):
    fs=byk[key]['facts'];n=[i for i,f in enumerate(fs) if a in f];assert len(n)==1,(key,a);fs[n[0]]=fs[n[0]].replace(a,b)
f='1943-frankfurt-feldbergstrasse-29-tenants'
rep(f,"In 1940 all seven tenants had an S. or a J. added to their names.","In 1940 all seven tenants have an S. or a J. after the first initial. Five of them were in the 1939 book too, without it.")
rep(f,"and these letters fit that. Five people with the J. were still listed in the 1941 book. In 1942 there were none.","and these letters fit that. The 1941 book lists five people with the J.: three from the year before, and two new names. The 1942 book lists none.")
rep(f,"We don't know what happened to these tenants. We also don't know how the Fischers came to rent there, which flat it was, or what they knew.","We don't know what happened to the tenants with an S. or a J. In 1940 one of them, a widow named O. S. Levi, was on the ground floor. The year before, two widows had been on that floor, so it may have had two flats, and we can't say the Fischers had hers. We also don't know how the Fischers came to live there, or what they knew.")
rep(f,"A book for a year was put together some months before, so people may have left earlier than it seems.","A year's book was probably put together before that year began, so people may have left earlier than it seems. For the history, see \"The names Israel and Sara\" among the sources.",'unsure')
rep(f,"V. [manager] Faßbender, Th., Ww. [the same in all five years]","V. [manager] Faßbender, Th., Ww. [The same people in all five years. The manager's address is Humboldt-Str. 12 in 1939 to 1941 and Wolfsgang-Str. 89 in 1942 and 1943. A T. after a name means a telephone. We leave those out below.]",'original')
g=[x for x in rec[f]['regions'] if x['label']=='1940'][0];g['note']='Seven tenants. Every one has an S. or a J.'
k=free_keys(1)[0]
card(k,'The names Israel and Sara, 1939, and the deportations from Frankfurt','German Wikipedia, "Namensänderungsverordnung," and English Wikipedia, "Memorial at the Frankfurt Grossmarkthalle"','1938 to 1945','https://de.wikipedia.org/wiki/Namensänderungsverordnung',
 ["A Nazi decree of August 1938 made Jews in Germany add a second first name from January 1939: Israel for men, Sara for women, unless they already had a name on an official list.","From October 1941 to September 1942 about 10,050 people were deported from the wholesale market hall in Frankfurt. As far as is known, 179 of all those deported lived through the war.","The memorial's page is at https://en.wikipedia.org/wiki/Memorial_at_the_Frankfurt_Grossmarkthalle","It's history around the house on Feldbergstrasse. Neither page names the house or its tenants."],['14'])
F['E']['14'][1]+=k
note('14',"They lived in Rödelheim until about 1942. The 1943 address book has him at Feldbergstrasse 29, in the Westend. By the same books, Jewish tenants had lived in that house until 1941. We don't know what became of them, or how the Fischers came to rent there. He died at home there in 1955.",
 "By 1932 he was living in Rödelheim, and he's still there in the 1942 address book. The 1943 book has him at Feldbergstrasse 29, in the Westend. The 1940 and 1941 books list tenants in that house with an S. or a J. added to their initials, almost certainly for Sara and Israel, the names the Nazi state forced on Jews. The 1942 book lists none of them. We don't know what became of them, or how the Fischers came to live there. He died at home there in 1955.")
note('31','In 1918 she was a widow in Rödelheim, on the same street as her father.','She was probably the widow Ernestine Marx listed in Rödelheim in 1918, on the same street as her father.')
F['E']['31'][1]+='ᔗ'
note('60','By 1891 he had a tavern in his own house at Weidenbornstrasse 35.','By 1891 he had a tavern at Weidenbornstrasse 35, and by 1901 he owned the house.')
fact('ᔗ',"The neighbors' names are the same in both lists.","The owners on either side, Ripps and Rühl, are the same in both lists.")
fact('ᔗ',"1901 and 1908: Hermann could sign for the firm of Friedrich Krebs, which made machines for printers in the rear building. Friedrich may have been his brother.","1901: Friedrich Krebs made machines for printers in the rear building, and Hermann could sign for the firm together with a Ph. Reuss. In 1908 he still could, and the firm had moved to Steinmetzstrasse 8. Friedrich may have been his brother.")
note('94',"The family probably came from the parish of Vandsburg, in West Prussia, now Więcbork in Poland. A list of its villages in 1809 has three Schauer households. No George is on it.","The family may have come from the parish of Vandsburg, in West Prussia, now Więcbork in Poland. A list of its villages in 1809 has three Schauer households. No George Schauer is on it.")
fact('ᔍ',"It shows that both rare names lived in one small parish.","It shows that both surnames lived in one small parish.")
fact('ᔍ',"the pastor of Vandsburg, West Prussia, listed","the pastor of Vandsburg listed")
note('54','His was the only Pulz house in town.',"His is the only Pulz house on that year's list, which is missing three house numbers.")
byk['ᒙ']['facts'].insert(2,"He is the only Pulz on the list. It covers 449 house numbers, and 270, 433 and 443 are missing.")
note('152',"A historian lists the Pommerenings among the farmers who moved in from nearer the sea and cleared the woods there, in the later 1500s and the 1600s.","A historian lists the Pommerenings among the farm families who moved to Grünwald and nearby villages from nearer the sea. Most such settlers came in the later 1500s and the 1600s, and had to clear the woods themselves. He gives no date for this family.")
rec['1898-map-hedemora-annestrand-farms']['title']='Four Annestrand farms on one map'
save()
edit('data/land.json',("The books show Jewish tenants in the house until 1941. We don't know what became of them.","The address books list tenants who were almost certainly Jewish here up to the 1941 book, and none in 1942. We don't know what became of them."),
 ("Hermine's grandfather Hermann Krebs had lived at number 57, and her mother at 58.","Hermann Krebs, probably Hermine's grandfather, had lived at number 57, and a widow named Ernestine Marx, probably her mother, at 58."))
s=open('data/land.json',encoding='utf-8').read();i=s.index('"Breitlacher Strasse 55, Rödelheim"');j=s.index('"d": "ᔕ"',i);s=s[:j]+'"d": ["ᔕ", "ᔖ", "ᔗ"]'+s[j+len('"d": "ᔕ"'):];json.loads(s);open('data/land.json','w',encoding='utf-8').write(s);print(k)
