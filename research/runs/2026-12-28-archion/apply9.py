"The rest of apply8, which stopped halfway: its text edits were made, then unescaped quote marks broke records.json. Run once."
import sys;sys.path.insert(0,'scripts')
p='capture/records/records.json';s=open(p,encoding='utf-8').read();a='is from "the parents," but nos.';assert s.count(a)==1
open(p,'w',encoding='utf-8').write(s.replace(a,'is from \\"the parents,\\" but nos.'))
from records import *
next(x for x in F['P'] if x[0]==87)[3]='living 1828'
L['87']['only'].remove([1851,'radowisk','lived']);save()
edit('data/family.json',("Johann Zisch's baptism at Pausa, about 1640 to 1650, on Archion.","Johann Zisch's baptism at Pausa, about 1640 to 1650. The church books aren't on Archion."))
edit('ancestry-research-instructions.md',
 ("**On Archion, with the pass:** Thierbach and Pausa church books,","**From the parish or the church archive (Pausa isn't on Archion, by Tim's search; Thierbach not checked):** Thierbach and Pausa church books,"),
 ("Try Vandsburg, if its baptisms for those years are there.","Try Vandsburg, if its baptisms for those years are there (books already used: [baptisms 1838 to 1845](https://www.archion.de/de/viewer/churchRegister/20078), [marriages 1852 to 1874](https://www.archion.de/de/viewer/churchRegister/20111))."))
edit('research/queue.md',("He didn't find August Kleinert's baptism from late July to October 1842.","August Kleinert's baptism wasn't found from late July to October 1842."),("Next: the baptism of Frederick's son William, March 29, 1872.","Next: the baptism of Frederick's son William, March 29, 1872. August Kleinert was born August 19, 1842: is his mother Charlotte Musolf?"))
print('ok')
