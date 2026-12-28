"Slavery in Brazil when the Bagbys landed. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
k=free_keys(1)[0]
card(k,'"Lei Áurea" (the Golden Law of 1888), English Wikipedia','Wikipedia','May 13, 1888','https://en.wikipedia.org/wiki/Lei_%C3%81urea',["Law no. 3,353 of May 13, 1888, ended slavery in Brazil.","Earlier laws had gone only part of the way. One of 1871 was about children born to enslaved mothers from then on, and one of 1885 about people of 60 and over.","It is history around the Bagbys. It doesn't name them."],['h22','h23'])
edit('src/old/page.html',("but his health failed. The Bagbys stayed.</p>","but his health failed. The Bagbys stayed.</p><p>Slavery was still legal in Brazil when they landed. It didn't end until May 13, 1888, seven years later.</p>"),
('>Anne Luther Bagby, English Wikipedia</a></small></div></article>','>Anne Luther Bagby, English Wikipedia</a>; <a href="https://en.wikipedia.org/wiki/Lei_%C3%81urea">the law of 1888, English Wikipedia</a></small></div></article>'))
save()
