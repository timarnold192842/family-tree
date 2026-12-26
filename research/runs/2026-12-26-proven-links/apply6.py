"Greene County Herald, 1920. Run once, December 26, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
N='research/runs/2026-12-26-proven-links/newspapers-2/1920-0';k1,k2=free_keys()[:2];L='Published 1920, in the public domain in the United States. Page image from the Library of Congress.'
record(k1,'1920-02-13-bud-hillman-birth-and-death','1920-02-13','A boy is born, and his mother dies','Newspaper',
 "Two notices on one page. On Friday, February 6, 1920, a boy was born to Mr. and Mrs. J. L. Hillman of Neely. The paper says J. L. \"is a son of Mr. and Mrs. C. H. Hillman,\" that people call him Bud, and that he is principal of the Pleasant Hill Consolidated School. A column away, his wife is listed among the deaths. Carrie Harvison Hillman died on Wednesday night, February 11, five days after the birth. She had been dangerously ill ever since.",
 ['h8','h16','h17'],'Neely, Greene County, Mississippi','Greene County Herald (Leakesville, Mississippi), February 13, 1920, page 3','https://www.loc.gov/resource/sn87065327/1920-02-13/ed-1/?sp=3',
 parts=[(N+'2-13-greene-county-herald-p3-birth-hillman-boy.jpg',0,.05,.97,.93),(N+'2-13-greene-county-herald-p3-death-carrie-harvison-hillman.jpg',0,0,1,1)],
 regions=[('His parents','"J. L. is a son of Mr. and Mrs. C. H. Hillman." They call him Bud.',0,0,.41,.96,.72),('Carrie\'s death','February 11, 1920, after the birth of the little boy.',1,.01,.24,.98,.97)],
 unsure="The paper prints C. H. Hillman. Ours is Charles M. It may be a printer's slip, but we haven't shown that. The boy isn't named.",width=1200,licence=L,publisher='Library of Congress')
record(k2,'1920-04-02-obituary-p-g-hillman-jr','1920-04-02',"Pink Hillman's son, and \"I am going to rest\"",'Obituary',
 "P. G. Hillman, Jr. was \"the son of Pink Hillman one of Greene Counties oldest gospel preachers.\" So Pinkney, Jimmye's great-grandfather, was a preacher, which we hadn't known. The son was born in October 1866 and died on December 28, 1919, leaving a wife, Mary Turner, and ten children. His last words, his pastor wrote, were \"I am going to rest.\"",
 ['h32'],'Greene County, Mississippi','Greene County Herald (Leakesville, Mississippi), April 2, 1920, page 3','https://www.loc.gov/resource/sn87065327/1920-04-02/ed-1/?sp=3',
 parts=[(N+'4-02-greene-county-herald-p3-obituary-p-g-hillman-jr.jpg',0,0,1,1)],regions=[('Son of Pink Hillman','One of the county\'s oldest gospel preachers.',0,.01,.36,.99,.49)],
 unsure='It says he had brothers and sisters but does not name them, so it does not mention Charles. The paper misprints oldest as "oldesa." The day of his birth is blurred, 10 or 16.',width=900,licence=L,publisher='Library of Congress')
G=F['GR'];E=F['E']
for p in F['HP']:
    if p[0]=='h8':
        a=next(s for s in["By a typed family history he was first married to Carrie Harvison, who died on February 11, 1920, at 23."] if s in p[4])
        p[4]=p[4].replace(a,"He was first married to Carrie Harvison. She died on February 11, 1920, at 23, five days after their son was born. That year he was principal of the Pleasant Hill school.")
    if p[0]=='h32':p[4]+=" His son's obituary calls him one of the county's oldest gospel preachers."
G['h16']=[3,"A birth notice of February 1920 says J. L. \"Bud\" Hillman is a son of Mr. and Mrs. C. H. Hillman of Neely. A typed family history calls him the son of Charles and Virginia. Jimmye's book calls Charles Hillman his grandpa. But ours is Charles M., and the paper prints C. H.","The 1900 or 1910 census of Greene County, with Joseph in Charles's house."]
G['h17']=[3,"The typed family history names her as Joseph's mother, and the 1920 notice calls his mother Mrs. C. H. Hillman. She was Charles's wife by the family genealogy and the memorials.","The 1900 or 1910 census of Greene County, with Joseph in Charles's house."]
for k in('h8','h16','h17'):E[k][1]+=k1
E['h32'][1]+=k2;save()
edit('src/book.md',("His father [[h8|Joseph]], called Bud, and his mother [[h9|Agnes Butler]] are named on a memorial, not in any record we have read.","His father [[h8|Joseph]], called Bud, and his mother [[h9|Agnes Butler]] are named as his parents on a memorial, not in any record we have read. Bud had been married before. In February 1920 the county paper announced that a boy was born to him and his wife, Carrie Harvison, and on the same page that she had died, five days after the birth.[^hwgch]"),
 ("[^hwjw]: ","[^hwgch]: [*Greene County Herald*](https://www.loc.gov/resource/sn87065327/1920-02-13/ed-1/?sp=3), February 13, 1920, page 3.\n[^hwjw]: "))
