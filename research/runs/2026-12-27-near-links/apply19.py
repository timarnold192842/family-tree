"House 661 told around the mason's two families, and three Fulda searches at the top of the list. Run once."
import sys,re;sys.path.insert(0,'scripts')
from records import *
p='src/old/page.html';s=open(p,encoding='utf-8').read()
a=s.index('<article id="story-1874">');b=s.index('<small>',a);
s=s[:a]+"""<article id="story-1874"><b>1874</b><div><h3>House 661</h3><p>The mason Franz Wilhelm Fischer lived at number 661 on Eichsfeld street in Fulda. He and his first wife, Barbara Krah, had five sons. Philipp lived a day. Johann Adam lived nine. Then came twins, and one of them was gone by spring. Two of the five grew up.</p><p>In May 1842 the eldest, Johann Christoph, died at 29. Barbara died that September. Two years later Franz Wilhelm was 60. He married a servant of 28, Anna Barbara Therese Kircher, and started again. Adolph was born in October 1845.</p><p>In April 1847 the other twin died, at 31. He was the last of the first five. Three weeks later Anna Barbara had a daughter, Juliana, who lived eight months. Konrad came in 1849. Franz Wilhelm died on April 10, 1851, and their fourth child, Maria Margaretha, was born that June.</p><p>Tim's line comes through Adolph, the first child of the second family.</p><p>The house was sold in a bankruptcy sale in 1853. A clerk had it, then a shoemaker. In October 1874 five houses in a row burned almost to the ground, and 661 was one of them. The shoemaker bought the lot next door and shared 661 with a neighbor, and by 1875 each of them had built a somewhat wider house.</p><p>All of this is on one page of the parish family book. Anna Barbara lived until 1883, and that's on it too.</p>"""+s[b:]
open(p,'w',encoding='utf-8').write(s)
def note(i,x,y):
    for r in F['P']:
        if r[0]==i:assert r[4].count(x)==1,(i,x);r[4]=r[4].replace(x,y);return
    raise SystemExit(i)
note(112,"He was 60, and a widower, when he married Anna Barbara Therese Kircher in 1844.","He had five sons with his first wife, Barbara Krah, and outlived all of them. He was 60, and a widower, when he married Anna Barbara Therese Kircher in 1844.")
note(225,"The parish family book says Krämer too.","The parish family book says Krämer too. One of the witnesses in 1776 was a Johann Adam Kraemer of Dietershan, so the name may have come from her side somehow. That's a guess.")
F['GR']['225'][2]="The baptism of September 11, 1780, in the Fulda cathedral books. The mother's surname was struck out there and changed to Jahn. If the struck word is Krämer, that would explain a lot."
F['GR']['448'][2]="The burial of Anna Catharina Fischer, born Dehler, between July 1775 and September 1776. It would show that the Anton of 1775, Martin's son, is the widower of 1776."
save()
edit('ancestry-research-instructions.md',("**Free, still to do, best first:**\n\n","""**Free, still to do, best first:**

**A, B and C: the Fischers of Eichsfeld street, Fulda (added to the top December 27, 2026).** Two generations hang on these.

- **A. Who was the mason's mother, Jahn or Krämer? (225)** Open [Fulda cathedral, baptisms, 2-03](https://data.matricula-online.eu/en/deutschland/fulda/DE-Ful3_JCL/2-03/), September 11, 1780, a daughter of the mason Anton Fischer. The mother's surname was written, struck out and changed to "Jahnin". Zoom in on the struck word. Is it Krämerin? If that doesn't settle it, try the [Lehnerz family book, 1714 to 1894](https://data.matricula-online.eu/de/deutschland/fulda/DE-Ful3_JCT/), part B, Dietershan, for Jahn and Krämer.
- **B. Was Martin Fischer Anton's father? (448, 449)** Open [Fulda cathedral, deaths, 4-01](https://data.matricula-online.eu/en/deutschland/fulda/DE-Ful3_JCL/4-01/), and look from July 1775 to September 1776 for Anna Catharina Fischer, born Dehler, wife of Anton, Eichsfeld street. If she died then, the widower of 1776 is Martin's son. Look too for a wife of Anton Fischer who died between 1780 and 1784, in case he married a third time.
- **C. Was one of the 1776 couple tied to the garrison?** The entry mentions a certificate from the garrison's chaplain. We don't know yet where the garrison's church books are. The diocese archive in Fulda could say.

"""),("6. **Anton Fischer** (224): the 1775 and 1776 marriages in DE-Ful3_JCL/3-01, and who Katharina Krämer was.","6. **Anton Fischer** (224): see A, B and C above."))
