"Story 1943f, Feldbergstrasse 29, on Tim's yes. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
from records import _j
A,wa=_j('data/app.json')
s='''<article id="story-1943f"><b>1943</b><div><h3>The names at Feldbergstrasse 29</h3><p>Every year Frankfurt printed a fat book of who lived where, house by house. In the 1943 book Friedrich Fischer, Jossy's father, has a new address: Feldbergstrasse 29, ground floor. The year before, he was still across town in Rödelheim. Jossy turned 15 that September.</p><p>The older books say who was in the house before. In 1939 there were ten names. B. Levi, a widow, was on the ground floor, and so was B. Eckmann, another. C. Metzger was a dressmaker. A. Blum, a merchant, was on the second floor, and L. Kahn was a merchant too.</p><p>In the 1940 book seven names are left, and each has a new letter in it. The dressmaker is now "Metzger, C. S." The merchant is "Blum, A. J." From January 1939 the Nazi state had forced Jewish women to add the name Sara and Jewish men the name Israel. The letters fit that, so these tenants were almost certainly Jewish.</p><p>The 1941 book has five people with a J. That October the mass deportations of Jews from Frankfurt began. In the 1942 book nobody in the house has the letter. Two tenants are left, a Mrs. Nebelung and a conductor named Neuberger, and both had come by the 1941 book. In 1943 there are nine again, and Friedrich is one of them.</p><p>The owner in all five years is A. Kahn, a manufacturer. The books put him in Switzerland.</p><p>We don't know what happened to the people with the letters. Some may have got away. We don't know how Friedrich got the flat, who had lived in it, or what he knew about them. The books don't say, and we've found nothing else that does.</p><p>He died at home at Feldbergstrasse 29 in January 1955. These are the names in the 1940 book: Levi, Metzger, Nachmann, Kahn, Blum, Küchler, Morgenstern. The 1941 book adds Strauss and Kuhn.</p><small>Frankfurt address books, 1939 to 1943, <a href="https://sammlungen.ub.uni-frankfurt.de/periodika/periodical/pageview/8743521">University Library J. C. Senckenberg</a>. Friedrich's death record, 1955. On the times: <a href="https://de.wikipedia.org/wiki/Namensänderungsverordnung">the forced names</a> and <a href="https://de.wikipedia.org/wiki/Erinnerungsstätte_an_der_Frankfurter_Großmarkthalle">the deportations from Frankfurt</a> (German Wikipedia)</small></div></article>
'''
A['story']['1943f']={'docs':['1943-frankfurt-feldbergstrasse-29-tenants','1945-06-frankfurt-ruins-aerial']}
if isinstance(A['story']['1951'].get('tour'),int):pass
for i in('7','14','15'):F['ST'].setdefault(i,[]).append('1943f')
r=next(x for x in F['P'] if x[0]==14)
a="He died at home there in 1955. He died of a heart attack, and had high blood pressure.";assert r[4].count(a)==1
r[4]=r[4].replace(a,"He died there at home in 1955, of a heart attack. He'd had high blood pressure.")
edit('src/old/page.html',('<article id="story-1940s">',s+'<article id="story-1940s">'))
edit('scripts/test.py',(".st').count()==90",".st').count()==91"))
save();wa(A)
