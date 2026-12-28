"Hermann Undeutsch in the 1940 Berlin address book. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
import json
k=free_keys(1)[0]
card(k,"Berlin address book, 1940: Hermann Undeutsch","Berliner Adreßbuch 1940, Zentral- und Landesbibliothek Berlin","1940","https://digital.zlb.de/viewer/image/34115495_1940/3212/",
 ["Hermann Undeutsch, a master painter, was at Kaiser-Wilhelm-Strasse 76 in Lankwitz, with a telephone.",
  "He is listed three times: among the residents, under his trade, and under the street.",
  "He is very probably Friedrich's son Hermann, a painter who lived in Lankwitz when he married in 1906. He would have been 60.",
  "A Hans Undeutsch, also a master painter, was at number 49 in the same street. The book doesn't say if they were related.",
  "We read this from the library's machine-made text, which has many mistakes, and haven't seen the page itself."],["48"])
save()
p='data/land.json';s=open(p).read()
i=s.index('"Kaiser-Wilhelm-Strasse 76, Lankwitz"');j=s.index('"d": "1906-07-28-marriage-hermann-undeutsch"',i)
s=s[:j]+'"d": '+json.dumps(k,ensure_ascii=False)+s[j+len('"d": "1906-07-28-marriage-hermann-undeutsch"'):]
s=s.replace('lists a master painter named H. Undeutsch here, with a telephone. He is very probably Hermann, Friedrich\'s son, a painter who','lists Hermann Undeutsch, a master painter, here, with a telephone. He is very probably Friedrich\'s son, a painter who')
open(p,'w').write(s);print(k)
