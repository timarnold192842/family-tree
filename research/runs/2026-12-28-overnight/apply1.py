"Story 1860: Hannah's family, and the sons-in-law, from the whole will of 1852. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
edit('src/old/page.html',("The will he'd made in 1852 also names Amanda. She isn't on the list, and we don't know why.</p>","The will he'd made in 1852 also names Amanda. She isn't on the list, and we don't know why.</p><p>The will tells us something the list doesn't. It speaks of \"Hannah and her Children Caroline and Harriett and Amanda.\" So when the neighbors came with their prices five years later, they were very likely pricing one family: Hannah, two of her daughters, and a grandchild with each. Henry had left them all to his daughter Melinda, in trust, so that her husband couldn't lose them to his debts.</p>"),
("His daughter Mary was dead, and her husband was to get nothing more.","His daughter Mary was dead, and her husband, James Madison Yarborough, was to get nothing more. He had the same surname, and may have been a relative."))
def note(i,x,y):
    for r in F['KP']:
        if r[0]==i:assert r[4].count(x)==1,(i,x);r[4]=r[4].replace(x,y)
note('k204',"He also had three daughters, Melinda, Mary and Stacy.","He also had three daughters, Melinda, Mary and Stacy. Mary's husband was a Yarborough too, James Madison Yarborough. In the will Henry said he'd held to the Christian religion \"for ten Years and More.\"")
save()
