"Fixes from claims-4. Run once."
import sys,json;sys.path.insert(0,'scripts')
from records import edit
for c in json.load(open('research/runs/2026-12-28-archion/claims-4/claims.json')):edit(c['file'],(c['now'],c['replace_with']))
import records as r
F,_=r._j('data/family.json');r.F.clear();r.F.update(F)
r.R[:]=r._j('capture/records/records.json')[0]
next(x for x in r.F['P'] if x[0]==87)[3]='living 1828'
r.L['87']['only'].remove([1851,'radowisk','lived'])
r.save()
edit('data/family.json',("Johann Zisch's baptism at Pausa, about 1640 to 1650, on Archion.","Johann Zisch's baptism at Pausa, about 1640 to 1650. The church books aren't on Archion."))
edit('ancestry-research-instructions.md',
 ("**On Archion, with the pass:** Thierbach and Pausa church books,","**From the parish or the church archive (Pausa isn't on Archion, by Tim's search; Thierbach not checked):** Thierbach and Pausa church books,"),
 ("Try Vandsburg, if its baptisms for those years are there.","Try Vandsburg, if its baptisms for those years are there (books already used: [baptisms 1838 to 1845](https://www.archion.de/de/viewer/churchRegister/20078), [marriages 1852 to 1874](https://www.archion.de/de/viewer/churchRegister/20111))."))
edit('research/queue.md',("Next: the baptism of Frederick's son William, March 29, 1872.","Next: the baptism of Frederick's son William, March 29, 1872. Also August Kleinert, born August 19, 1842: is his mother Charlotte Musolf?"))
print('ok')
