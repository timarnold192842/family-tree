"Corrections from the second look at December 27. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
def sub(path,*pairs):
    s=open(path,encoding='utf-8').read()
    for x,y in pairs:assert s.count(x)==1,(path,s.count(x),x[:70]);s=s.replace(x,y)
    open(path,'w',encoding='utf-8').write(s)
sub('src/old/page.html',
 ("We don't know why he was with Grady and not with his parents. When John died in 1922 he was a widower again, and the son","John was a widower again by then, living with his daughter Etta in the same district. That may be why Albert was with Grady. When John died in 1922, the son"),
 ("1900 and 1910 censuses, Wolf Pen, Georgia; John Lee's 1922 death certificate</small>","1900, 1910 and 1920 censuses, Wolf Pen, Georgia; John Lee's 1922 death certificate</small>"),
 ("John seems to have married again after Celia died, so Albert may be a half-brother. His own obituary might name his parents, and Homer's too.","In 1920 an Albert C. Lee, 10, was living with Homer's brother Grady, and the census calls him Grady's brother. He was born about eight years after Celia died, so he was very likely a half-brother. We haven't shown that he's the Albert of Rockmart, or who his mother was."),
 ("One settler wrote that people often came in with great hopes and burst into tears.","One settler wrote about the country around Saginaw. People often came in with great hopes, he said, and burst into tears."),
 ("The poorest village in Germany, he wrote, had palaces compared with this.","Even next to Frankenmuth, the biggest of the settlements, the poorest village in Germany had palaces."),
 ("Six years later Jobst Undeutsch came to court, for himself, his brother Christoph and his sisters Maria and Catharina.","Six years later Jobst Undeutsch came to court for himself and his brother Christoph. With him was a linen weaver from Borna, the husband of his sister Maria, who spoke for her and for another sister, Catharina."),
 ("They were as close to Ursula by blood as Gall and Peter were, he said, and they wanted their share.","They were as close to Ursula by blood as Gall and Peter were, they said, and they wanted their share."),
 ("And here is Jacob, naming his son Jobst.","And here is a Jacob, very likely that brother, who named a son Jobst."))
def row(t,i):return next(r for r in F[t] if str(r[0])==i)
def note(t,i,x,y):
    r=row(t,i);assert x in r[4],(i,x);r[4]=r[4].replace(x,y)
note('P','98516',"By September 1587 he was dead, and Caspar was paying a stepmother, Katharina, what he had left her.","By July 1587 he was dead, and Caspar had paid his stepmother, Katharina, what Hans had left her.")
note('P','19',"She married Herman about 1894,","She married Herman about 1895,")
for i in('38','39'):F['GR'][i][2]=F['GR'][i][2].replace('about 1894','about 1895')
note('P','22',"and it was still his home 50 years later.","and his 1979 obituary says he had lived there before the nursing home.")
note('KP','k104',"He was in Hall County, Georgia, in 1820 and 1830, with a wife and young children, and later a farmer in Walker County.","He was probably the Lewis R. Powell of Hall County, Georgia, in 1820 and 1830, with a wife and young children, though that man's ages come out about ten years younger. Later he was a farmer in Walker County.")
F['GR']['24576'][1]=F['GR']['24576'][1].replace("In 1630 one of the sons of Gall's brother Jacob is called Jobst, which fits a grandfather of that name.","In 1630 a Jacob Undeutsch, very likely Gall's brother, had a son called Jobst, which fits a grandfather of that name.");assert 'very likely Gall' in F['GR']['24576'][1]
F['GR']['12289'][1]+=" Her first name comes only from the online tree and the list of Jacob's daughters."
n=0
D='research/runs/2026-12-26-keystones/michigan/1900-merritt-zoellman-michael-susanna-as-selwin.jpg'
for r in R:
    f=r['file']
    if f=='1920-01-census-wolf-pen-john-lee-etta-bailey.jpg':r['unsure']=r['unsure'].replace("The next family, Joseph","The family just before, Joseph");n+='just before' in r['unsure']
    if f=='1830-census-lewis-powell-hall.jpg':r['unsure']="The ages don't agree. This page makes him born after 1800, and so does 1820, when he was 16 to 26. The 1850 census makes our Lewis born about 1792.";n+=1
    if f=='1840-census-slayton-dekalb.jpg':r['text']=r['text'].replace("He was between 30 and 40, and a woman","The older man there was between 30 and 40, and a woman").replace("was in his house. She was","was in the house. She was");n+='older man there' in r['text']
    if f=='1614-11-09-ordination-johannes-nagler.jpg':r['text']+=" The heading, Rodau, is the parish where he was pastor from 1619.";n+=1
    if f=='1900-census-zoellman-as-selwin-merritt.jpg':
        i=Image.open(D).convert('RGB');w,h=i.size;i=i.crop((int(w*.1),int(.5352*h),int(w*.97),int(.6162*h)));i.resize((2400,int(i.height*2400/i.width)),Image.LANCZOS).save('capture/records/'+f,quality=86)
        r['regions'][0].update(x=.02,y=.19,w=.96,h=.35);r['regions'][1].update(x=.02,y=.54,w=.96,h=.17);n+=1
for c in S:
    for j,x in enumerate(c.get('facts',[])):
        if x.startswith("Gall's brother promised to help"):c['facts'][j]="Thomas's elder brother, also named Gall, promised to help with a wedding of three tables, if Thomas should ever marry.";n+=1
assert n==6,n
a,b,c3=free_keys(3)
card(a,'1820 census, Hall County, Georgia: Lewis R. Powel','National Archives, scanned by the Internet Archive','1820','https://archive.org/details/populationsc18200006unit/page/n84',["Lewis R. Powel, with one man of 16 to 26, one woman of 16 to 26 and a girl under 10.","The ink is faint. The printed index agrees on the name.","Nobody was enslaved in the house."],['k104'])
card(b,'The Cherokee Land Lottery, by James F. Smith, 1838','Printed in New York, 1838','1838','https://archive.org/details/cherokeelandlott00smit',["Page 38: lot 66 in the 10th district, 1st section, went to \"Peter Y. Crow, Higginbotham's, Rabun.\"","It doesn't say anything about his family."],['k202'])
card(c3,'John Posey and his neighbors, 1850, and the Poseys of Henderson County, North Carolina','1850 census, Cass County, Georgia; Sadie Smathers Patton, The Story of Henderson County, 1947, pages 38 and 65','1850 and 1947','https://archive.org/details/storyofhenderson00patt',["1850: John Posey, 41, born in North Carolina, with Susan, 32, Sarah, Benjamin, 2, and Rachel, six months. Next door was Sarah Williamson, 47, born in North Carolina.","The local history says Benjamin Posey married Rachel Williamson in 1802 and had ten children in the Mills River valley. It doesn't name the children or give a source."],['k98'])
F['E']['k104'][1]+=a;F['E']['k202'][1]+=b;F['E']['k98'][1]+=c3
sub('capture/period/period.json',("John Countryman is buried at Live Oak.","John Countryman is probably buried at Live Oak."))
P=json.load(open('capture/period/period.json'));t=next(p for p in P if p['file']=='1852-loehe-newsletter-tears-and-woods.jpg')['text'];sub('capture/period/period.json',(t,t+" The settlement he names is Frankenmuth."))
sub('src/book.md',("and maybe the Pommerenings of farm number 24.","and possibly, though it now looks unlikely, the Pommerenings of farm number 24."),
 ("then crossed it out and put \"seller\" instead. So we still don't know who Jobst's father was.","then crossed it out and put \"seller\" instead. The court books name all five of Veit's children, and Jobst isn't one of them. So we still don't know who Jobst's father was."))
save()
