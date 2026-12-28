"Prussia and Deutschkreutz. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
k=free_keys(2)
card(k[0],"The Protestant villagers of Vandsburg parish in 1809",'Hans Jürgen von Wilckens, in Deutsche Wissenschaftliche Zeitschrift für Polen, no. 28 (1934), pages 1 to 18','1809','https://archive.org/details/dlibra.bibliotekaelblaska.pl.010368-1934-28.15982075',
 ["In 1809 the pastor of Vandsburg, West Prussia, listed the Protestants in his villages, house by house. It was printed in 1934.","It has three Schauer households: the farmer Daniel at Mühlenkabel, and Michael, an innkeeper, and Jakob, a miller, at Pempersin.","At Grünlinde was the farmer Johann Schliep, 38, with his wife, Barbara, and their son Georg, 7.","No George Schauer or Louise Schliep is on it. It leaves out the town of Vandsburg itself.","It shows that both rare names lived in one small parish. It doesn't show that any of these people are ours."],['94','95','47'])
card(k[1],"The farmers who settled the woods of southern Pomerania",'Emil Gohrbandt, in Baltische Studien, new series 38 (1936), pages 214 to 218','1936','https://archive.org/details/rcin.org.pl.WA308_1387_P369-Bd38_BALTISCHE-STUDIEN_I_14169',
 ["Gohrbandt says the empty south of Pomerania was settled mostly from the later 1500s into the 1600s, by farmers who cleared the woods.","He lists the Pommerenings among the families that moved in from villages nearer the sea, and Grünewald as one of the places they went.","He gives no first names and no dates for them."],['152','76'])
def note(i,a,b):
    for r in F['P']:
        if str(r[0])==i:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b);return
    raise SystemExit(i)
note('94','which says he was born in Germany.','which says he was born in Germany. The family probably came from the parish of Vandsburg, in West Prussia, now Więcbork in Poland. A list of its villages in 1809 has three Schauer households. No George is on it.')
note('95','a name found around Vandsburg in West Prussia.','a name found around Vandsburg in West Prussia. In 1809 a farmer named Johann Schliep lived in the same parish as three Schauer households, with a son of seven.')
note('54','who may have been his father.','who may have been his father. His was the only Pulz house in town.')
note('152',"He may have been Erdmann's father or grandfather.","He may have been Erdmann's father or grandfather. A historian lists the Pommerenings among the farmers who moved in from nearer the sea and cleared the woods there, in the later 1500s and the 1600s.")
for i in('94','95','47'):F['E'][i][1]+=k[0]
for i in('152','76'):F['E'][i][1]+=k[1]
save();print(k)
