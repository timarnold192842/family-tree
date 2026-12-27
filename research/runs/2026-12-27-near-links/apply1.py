"Gall Undeutsch died during the Thirty Years' War, not of it. Asked by Tim. Run once, December 27, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
def note(i,x,y):
    r=next(r for r in F['P'] if r[0]==i);assert x in r[4],(i,x);r[4]=r[4].replace(x,y)
note(6144,"He died in the Thirty Years' War, deep in debt. In 1643 his widow, Anna, and the children couldn't work the land or pay what he owed.","He died about 1641, by a local historian's reading of the court books. That was during the Thirty Years' War, but nothing we've read says how he died. He left debts. In 1643 his widow, Anna, told the court that in the \"hard run of war\" she and the children could neither work the land nor pay.")
note(3072,"after his father, Gall, died in the war.","after his father, Gall, died, about 1641.")
edit('src/old/page.html',("Gall was a miller. He died in the Thirty Years' War and left her with children and heavy debts. In 1643 she told a court they could neither work the land nor pay.","Gall was a miller. He died about 1641 and left her with children and heavy debts. We don't know what he died of. It was the middle of the Thirty Years' War, and in 1643 she told a court that in the \"hard run of war\" they could neither work the land nor pay."))
save()
