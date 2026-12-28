"Fixes from claims-9. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
rec={r['file'][:-4]:r for r in R}
def rr(f,q,a,b):assert rec[f][q].count(a)==1,(f,a);rec[f][q]=rec[f][q].replace(a,b)
rr('1880-census-van-buren-john-countryman','text',"and we don't know of anybody his mother could be.","and nobody we know of fits his mother well.")
rr('1873-03-03-marco-polo-list-died-on-the-voyage','unsure',"it's 6 people of 15 and up and 23 children of 7 and under.","it's 6 people of 15 and up and 23 children of 7 and under. One of the six, a girl, may be 13, not 15.")
F['GR']['24629'][1]+=" We've seen Johannes's statement only in a printed copy."
save()
edit('src/old/page.html',("<p>They seem to have come later that year.","<p>Michael's wife and daughter seem to have come later that year."))
edit('capture/marks/marks.json',("John G. crossed from Bavaria in 1853, and the trip took nine weeks.","John G. came from Bavaria in 1853. The book says nine weeks at sea."))
edit('src/book.md',("Ten days behind the *Celle* came another ship","About ten days behind the *Celle* came another ship"))
