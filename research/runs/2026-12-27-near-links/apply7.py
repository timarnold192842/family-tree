"Christoph Undeutsch, town judge of Borna, and Joseph or Jobst. Run once, December 27, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
a,=free_keys(1)
card(a,"Borna town book no. 101: Christoph Undeutsch, town judge, and his brother Jacob, 1617",'Saxon State Archive, Dresden, 12613 Gerichtsbücher, GB AG Borna Nr. 101','May 21, 1617','https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=36c420de-e760-46eb-a1fa-179ce6590c57#digitalisat',[
 "Jacob Undeutsch of Borna had died. His widow, Eva, and his children sold his house for 250 gulden.",
 "Mr. Christoph Undeutsch, \"weilandt Stadtrichter alhier,\" late town judge here, had left 700 gulden to \"seinen bruder Jacob,\" his brother Jacob, shortly before he died.",
 "Of that, 100 gulden were to go to the school and 50 to the poor chest or the school. The page says it both ways.",
 "Jacob's children were Joseph and Christoph, both away from Borna, Catharina, from his first marriage, and Maria, from his second.",
 "In the Mühltroff court book of 1630 the first of the four is called Jobst. Both names are clear.",
 "Neither book says who Jacob's father was."],['12288','24576'])
F['E']['12288'][1]+=a;F['E']['24576'][1]+=a
def rep(o,i,x,y):
    assert x in o[i],x;o[i]=o[i].replace(x,y)
rep(F['GR']['24576'],1," In 1630 a Jacob Undeutsch, very likely Gall's brother, had a son called Jobst, which fits a grandfather of that name. It's a clue, not proof."," Jacob had a son who is called Jobst in a court book of 1630, which would fit a grandfather of that name. But a page of 1617 calls what is very probably the same son Joseph, so the name doesn't help much.")
r=next(r for r in F['P'] if r[0]==12288);rep(r,4," Ursula Undeutsch, the wife"," He probably had another brother, Christoph, who was town judge of Borna and left Jacob 700 gulden. Ursula Undeutsch, the wife")
p='src/old/page.html';h=open(p,encoding='utf-8').read()
i=h.index('<p>This matters to us for one more reason.',h.index('id="story-1630"'));j=h.index('<small>',i)
new="<p>Jacob's children had already come into some money at Borna. His brother Christoph had been the town judge there, and shortly before he died he left Jacob 700 gulden. A page of 1617 says so. That makes Christoph, very likely, one more brother of old Gall the miller.</p><p>We don't know for certain who their father was. We think it was Jobst, the miller before them. A grandson with the same name looked like a good sign. But the page of 1617 calls him Joseph, or somebody we take to be him. Perhaps one of the clerks got it wrong, and we can't tell which.</p>"
h=h[:i]+new+h[j:];k=h.index('<small>',i);x='Mühltroff court books nos. 061, 062 and 064 (in German)';assert h[k:k+200].count(x)==1
h=h[:k]+h[k:].replace(x,'Mühltroff court books nos. 061, 062 and 064, and Borna town book no. 101 (in German)',1);open(p,'w',encoding='utf-8').write(h)
p='data/story_trees.json';t=open(p,encoding='utf-8').read()
for x,y in(('{"n": "Jobst", "x": "came to court"}','{"n": "Jobst", "x": "came to court. Borna calls him Joseph"}'),('{"n": "Ursula", "w"','{"n": "Christoph", "q": 1, "x": "town judge of Borna. He left Jacob 700 gulden"}, {"n": "Ursula", "w"')):
    assert t.count(x)==1,x;t=t.replace(x,y)
open(p,'w',encoding='utf-8').write(t)
save()
