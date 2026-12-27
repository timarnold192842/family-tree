"Albert Lee found, John Lee in 1920, and Nancy Crow in 1880. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-27-open-ends/soundex/';a,b,c=free_keys(3)
L=dict(licence='U.S. census. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, scanned by the Internet Archive',width=2400)
record(a,'1920-01-census-wolf-pen-albert-lee','1920-01','Albert, Homer\'s brother','Census',
"Albert C. Lee, 10, was living with Grady Lee and his family at Wolf Pen in January 1920. The page calls him Grady's brother. Grady was one of John and Celia Lee's children, and so was Homer. But Celia died in 1901, about eight years before Albert was born. So he was very likely John's son by his second wife, and Homer's half-brother. In 1985 Homer's obituary named \"a brother, Albert Lee, Rockmart.\"",
['k48','k24'],'Wolf Pen, Bartow County, Georgia','1920 U.S. census, Bartow County, Georgia, Wolf Pen, enumeration district 15, sheet 6B, lines 61 to 65. Internet Archive','https://archive.org/details/14thcensusofpopu235unit/page/n138',
[(D+'1920-bartow-ga-census-grady-lee-and-brother-albert-crop.jpg',0,0,1,1)],[('Albert C. Lee, brother, 10','His father was born in South Carolina, his mother in Georgia.',0,.03,.68,.97,.84),('Grady V. Lee','Head of the house, 24, a farmer.',0,.03,.09,.97,.26)],
unsure="The page doesn't say who Albert's parents were. That he's the Albert of Rockmart is likely, not shown.",original='61 Lee Grady V., head, 24, Georgia; father South Carolina, mother Georgia; farmer\n62 Sarah G., wife, 24\n63 Lelia P., daughter, 3\n64 Laura L., daughter, 1\n65 Lee Albert C., brother, 10, single; father South Carolina, mother Georgia',**L)
record(b,'1920-01-census-wolf-pen-john-lee-etta-bailey','1920-01','John Lee, father, 68','Census',
"In January 1920 John W. Lee was a widower of 68, living with his daughter Etta Bailey at Wolf Pen. Etta, 29, was a widow herself, running the farm with four small children. John couldn't read or write. The page says he and both his parents were born in South Carolina. He died two years later.",
['k48'],'Wolf Pen, Bartow County, Georgia','1920 U.S. census, Bartow County, Georgia, Wolf Pen, enumeration district 15, sheet 6A, lines 23 to 37. Internet Archive','https://archive.org/details/14thcensusofpopu235unit/page/n137',
[(D+'1920-bartow-ga-census-john-w-lee-with-daughter-etta-bailey-crop.jpg',0,0,1,1)],[('John W. Lee, father, 68','South Carolina three times: for him, his father and his mother.',0,.03,.875,.97,.94),('Etta Bailey, 29','She was 11 in the 1900 census.',0,.03,.565,.97,.635)],
unsure="His age keeps changing: 38 in 1900, 55 in 1910, 68 here. In 1900 his parents were down as born in Georgia. The next family, Joseph and Mary K. Bailey, may be another daughter's.",original='32 Bailey Etta, head, 29, widowed, Georgia, farmer\n33 Maxie F., 10\n34 Cora L., 8\n35 Minnie D., 6\n36 C. E., son, 4\n37 Lee John W., father, 68, widowed, South Carolina, South Carolina, South Carolina',**L)
record(c,'1880-06-21-census-nancy-crow-bartow','1880-06-21','Nancy Crow, next door to Eli','Census',
"Nancy Crow, a widow, was keeping house in Bartow County in June 1880 with a grandson, Ed, 10. Next door was E. M. Crow, 48. Thirty years before, a Nancy Crow had two young people in her house: Eli M., 18, and Margaret, who was probably our Margaret. This looks like the same mother and son. Margaret Countryman was living about forty houses away.",
['k203','k101'],'Bartow County, Georgia','1880 U.S. census, Bartow County, Georgia, 851st district, enumeration district 3, page 29, dwellings 182 and 183. Internet Archive','https://archive.org/details/10thcensusl0134unit/page/n53',
[(D+'1880-bartow-ga-census-nancy-crow-next-to-eli-crop.jpg',0,0,1,1)],[('Nancy Crow, 60, widowed','With Ed, 10, her grandson.',0,.04,.64,.99,.96),('E. M. Crow, 48','Next door, with his wife and two daughters.',0,.04,.09,.99,.63)],
unsure="She should be about 65 by the 1850 census, and the page says 60. It doesn't say how she and E. M. were related, or mention Margaret.",original='45 Crow E M, 48, married, farmer, Georgia, S.C., S.C.\n46 M S, 47, wife\n47 Martha, 18, daughter, Alabama\n48 Nancy E, 11, daughter, Georgia\n49 Crow Nancy, 60, widowed, keeps house, South Carolina, S.C., S.C.\n50 Ed, 10, grandson, going to school',**L)
F['E']['k48'][1]+=a+b;F['E']['k24'][1]+=a;F['E']['k203'][1]+=c
def note(i,x,y):
    r=next(r for r in F['KP'] if r[0]==i);assert x in r[4],(i,x);r[4]=r[4].replace(x,y)
note('k48',"His parents haven't been found.","In 1920 he's 68, a widower living with his daughter Etta, and he and both his parents are down as born in South Carolina. His parents haven't been found.")
note('k24',"His own obituary names a brother we didn't know about, Albert Lee of Rockmart. He may be a half-brother.","His own obituary names a brother, Albert Lee of Rockmart. In 1920 an Albert, 10, was living with their brother Grady. He was born about 1909, after Homer's mother died, so he was very likely a half-brother.")
r=next(r for r in F['KP'] if r[0]=='k203');r[4]+=" In 1880 she was a widow, keeping house with a grandson of 10, next door to E. M. Crow, who was probably the Eli of her 1850 household. Margaret lived about forty houses away."
def sub(path,x,y):
    s=open(path,encoding='utf-8').read();assert s.count(x)==1,(s.count(x),x);open(path,'w',encoding='utf-8').write(s.replace(x,y))
sub('src/old/page.html',"Was Albert the child of that second marriage, or one born later? It would explain why nobody listed him in 1900.","Then the 1920 census turned him up. Grady Lee, another of the brothers, was farming at Wolf Pen with his wife and two little girls, and with them was Albert C. Lee, 10, \"brother.\" He was born about 1909, long after Celia died. So he was very likely John's son by Fannie, or at least by a second wife, and Homer's half-brother. We don't know why he was with Grady and not with his parents.")
sub('src/old/page.html',"An index lists a J. F. Countryman in an Alabama regiment in 1865, and we can't tell if that was him.","An index lists a J. F. Countryman in an Alabama regiment in 1865. That may have been another man, a John Countryman about the same age who was raising a family in St. Clair County, Alabama.")
raw=open('data/app.json',encoding='utf-8').read();app=json.loads(raw);app['story']['1985']['docs']=['1985-01-20-obituary-homer-lee','1920-01-census-wolf-pen-albert-lee','1900-06-04-census-wolf-pen-lee','1910-04-27-census-wolf-pen-john-lee']
for kw in(dict(indent=1),dict(indent=2)):
    if json.dumps(json.loads(raw),ensure_ascii=False,**kw).strip()==raw.strip():open('data/app.json','w',encoding='utf-8').write(json.dumps(app,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''));break
else:raise SystemExit('app.json layout')
save()
