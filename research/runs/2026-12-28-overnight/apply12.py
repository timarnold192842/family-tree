"Henry Yarbrough in Abbeville, 1830 and 1840; Covington Guinn, postmaster. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-28-overnight/south/'
CEN='U.S. census. Public record. Film of the National Archives, on the Internet Archive.'
k=free_keys(3)
record(k[0],'1840-census-abbeville-yarbrough','1840','Henry Yarbrough in South Carolina, and eleven people he enslaved','Census',
 "H. Yarbrough was still in Abbeville District in 1840, a man in his fifties with a woman the same age. Two sons were 15 to 19, which fits John and Henry. The facing page counts eleven people he enslaved: five boys and men and six girls and women, seven of the eleven under ten years old. The census didn't write down their names. Two sheets before is J. M. Yarbrough, in his twenties, with a wife and two small girls. In his will of 1852 our Henry names a son-in-law, James Madison Yarborough, with two girls. So the family very probably moved to Georgia between 1840 and 1850.",
 ['k204','k205'],'Abbeville District, South Carolina','1840 U.S. census, Abbeville District, South Carolina, sheets 32 and 34 and the page facing 34. National Archives','https://archive.org/details/populationsch1840507unit/page/n66',
 [(D+'1840-abbeville-sc-census-h-yarbrough-enslaved-crop.jpg',0,0,1,1),(D+'1840-abbeville-sc-census-j-m-yarbrough-crop.jpg',0,0,1,1)],
 [('H. Yarbrough','On the facing page: 3 males under 10, 1 of 10 to 23, 1 of 24 to 35; 4 females under 10, 2 of 24 to 35. Total in the house, 17.',0,.035,.418,.78,.455),('J. M. Yarbrough','A man and a woman of 20 to 29, and two girls under 5.',1,.02,.40,.62,.78)],
 unsure="Only heads of houses are named. The top picture joins two facing pages, and the rows slant, so we matched them by the total: 6 and 11 make 17. One small thing doesn't fit: we thought the Elizabeth of 18 at Henry's in 1850 might be J. M.'s daughter, and she'd have been 8 here.",
 original="[Sheet 34, left-hand page:] H Yarbrough. Free white males: 1 of 10 to 15; 2 of 15 to 20; 1 of 50 to 60. Females: 1 of 15 to 20 [?]; 1 of 50 to 60.\n[Facing page:] SLAVES. Males: under 10, 3; 10 to 24, 1; 24 to 36, 1. Females: under 10, 4; 24 to 36, 2. TOTAL 17. Employed in agriculture 8.\n\n[Sheet 32, last line:] J M Yarbrough. Males: 1 of 20 to 30. Females: 2 under 5; 1 of 20 to 30.\n\nNeighbors of H Yarbrough, in order: Jno Kennedy, Jas Lesley, Jno Wideman, [H Yarbrough], L Fulton, D Stoddes [?], H Spence.",width=2000,licence=CEN,publisher='National Archives, on the Internet Archive')
record(k[1],'1843-official-register-rising-fawn-postmaster','1843','The postmaster of Rising Fawn','Book',
 "The government's list of its employees for 1843 has Covington C. Guinn as postmaster at Rising Fawn, in Dade County, Georgia. His pay was $5.56. He was about 32. It puts him in the county seven years before the first census we have of him there.",
 ['k110'],'Rising Fawn, Dade County, Georgia','Official Register of the United States, 1843, page 333','https://archive.org/details/officialregister12united/page/n636/mode/1up',
 [(D+'1843-official-register-p333-guinn-postmaster-crop.jpg',0,0,1,1)],[('Rising Fawn','Dade. Covington C. Guinn. 5 56. 11 76.',0,.03,.42,.97,.66)],
 original="Rising Fawn ..... | Dade ........ | Covington C. Guinn | 5 56 | 11 76",unsure="The first sum is his pay and the second is what the post office brought in.",licence='U.S. government publication, 1843. Public domain.',publisher='Internet Archive',width=1900)
rec={r['file'][:-4]:r for r in R}
def rep(f,a,b,q='text'):
    r=rec[f];assert r[q].count(a)==1,(f,a);r[q]=r[q].replace(a,b)
b='1830-census-abbeville-yarbrough'
rec[b]['title']='The Yarbroughs, very probably, before Georgia'
rec[b]['text']+=' The line above his is James Powell, with a woman the same age. In his will our Henry names a James Powell as the husband of his daughter Stacy.'
rep(b,"Only Henry is named, so this rests on the ages.","Only Henry is named, so this rests on the ages and on James Powell next door.",'unsure')
def note(i,a,bb):
    for r in F['KP']:
        if r[0]==i:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,bb);return
    raise SystemExit(i)
note('k204','He was probably the Henry Yarbrough in Abbeville District in 1830.',"He was very probably the Henry Yarbrough in Abbeville District in 1830 and 1840. Two of his sons-in-law's names turn up beside that Henry: a James Powell on the next line in 1830, and a J. M. Yarbrough close by in 1840.")
note('k204','The Henry of 1830 enslaved three people. When our Henry died it was 23,','The Henry of 1830 enslaved three people, and in 1840 it was eleven. When our Henry died it was 23,')
note('k205','She was probably in Abbeville District in 1830.','She was very probably in Abbeville District in 1830 and 1840.')
note('k110',"farmed at Rising Fawn, in Dade County, Georgia.","farmed at Rising Fawn, in Dade County, Georgia. He was postmaster there in 1843.")
note('k98',"In 1850 John had a small Benjamin and a baby Rachel, and a Sarah Williamson lived next door.","In 1820 that Benjamin had two boys of 10 to 15, and John was about nine to eleven. In 1850 John had a small Benjamin and a baby Rachel, and a Sarah Williamson lived next door.")
F['E']['k204'][1]+=k[0];F['E']['k205'][1]+=k[0];F['E']['k110'][1]+=k[1]
save()
edit('src/book.md',("probably from Abbeville District, with George's parents","very probably from Abbeville District, with George's parents"))
edit('src/old/page.html',("Three are on the 1830 census line of a Henry Yarbrough in South Carolina, who was probably ours.","Three are on the 1830 census line of a Henry Yarbrough in Abbeville District, South Carolina, who was very probably ours, and eleven are on his line in 1840. Seven of the eleven were under ten."))
p='data/app.json';raw=open(p,encoding='utf-8').read();d='"1830-census-abbeville-yarbrough-facing-page"'
assert raw.count(d)==1;raw=raw.replace(d,d+', "1840-census-abbeville-yarbrough"');json.loads(raw);open(p,'w',encoding='utf-8').write(raw);print(k)
