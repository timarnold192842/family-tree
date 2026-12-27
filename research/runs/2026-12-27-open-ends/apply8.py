"21 pictures and maps of places, two Arndt homes, the 1919 farm directory, and a Posey lead. Run once, December 27, 2026."
import sys,json,re;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-27-open-ends/places/';fi=json.load(open(D+'finds.json'))
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();per=json.loads(raw);have={p['file'] for p in per}
KIND={0:'Book page',3:'Map',15:'Print',24:'Drawing'}
TEXT={0:"A farm directory of 1919 with a map. Each road has a number, and each farmer is listed with the number of his road. John M. Arnold and his wife, Mary, were on road 71 with sons Adam, Alfred and Edmund. They owned 100 acres and had a telephone. Look for 71 near the right side, just above the arm that reaches toward Bay City. George L. Arnold, one line up with 67 acres, was his brother. Their father had given him 66 1/3.",
 25:"The railroad hotel is on the left and the station is on the right. The picture isn't dated, but it's probably from about 1900. Stig and Britta were living in Ludvika around 1960, long after."}
DATE={3:'1950',4:'1950',5:'1950',6:'1906',7:'1906',10:'1906',11:'1950',13:'1950',14:'1950',23:'June 15, 1900',25:'Not dated',26:'August 8, 1989'}
TITLE={0:'The Arnolds on road 71'}
for i in(0,3,4,5,6,7,10,11,12,13,14,15,16,18,19,20,21,23,24,25,26):
    f=fi[i];n=f['file'].split('/')[-1];assert n not in have,n
    im=Image.open(D+n).convert('RGB');im.thumbnail((2400,2800));im.save('capture/period/'+n,quality=84)
    k=KIND.get(i) or('Map' if 'map' in n or 'crop' in n else 'Photograph')
    if i==16:k='Print'
    per.append(dict(file=n,date=DATE.get(i,f['date']),title=TITLE.get(i,f['title']),kind=k,text=TEXT.get(i,f['text']),people=f['people'],place=f['place'],source=f['source'],url=f['url'],licence=f['licence'],regions=[],original='',english='',unsure=f.get('unsure','')))
lay=dict(indent=1) if raw[:300].count('\n')>=2 else {}
open(P,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,**lay)+('\n' if raw.endswith('\n') else ''))
s=open('data/land.json',encoding='utf-8').read();a='  {"id": "fillmore"';assert s.count(a)==1
new='''  {"id": "grant", "k": "House", "n": "247 North Grant, Bay City", "f": "a", "at": [-83.881316, 43.591305], "p": ["10", "11", "5"], "y": [1948, 1948], "near": 0, "x": "Arthur and Mabel Arndt's home, by the 1948 city directory. He laid carpet for a carpet cleaning company. Their daughter Janet was about 15. We haven't checked whether today's house is the same one.", "adr": "247 N Grant St, Bay City, MI 48708"},
  {"id": "farragut", "k": "House", "n": "226 North Farragut, Bay City", "f": "a", "at": [-83.880118, 43.590835], "p": ["10", "11", "5"], "y": [1952, 1952], "near": 0, "x": "Arthur and Mabel Arndt's home by 1952, about a block from their last one. Janet lived here too, and worked as an office secretary at the county probation department. She married Norman the next year. We haven't checked whether today's house is the same one.", "adr": "226 N Farragut St, Bay City, MI 48708"},
'''
s=s.replace(a,new+a);json.loads(s);open('data/land.json','w',encoding='utf-8').write(s)
k=free_keys(1)[0]
card(k,'Bay City directories, 1948 and 1952','R. L. Polk and Company, on the Internet Archive','1948 and 1952','https://archive.org/details/bay-city-directory-1952/page/n27/mode/1up',["1948, page 28: Arthur W. Arndt and Mable, 247 North Grant. He was a carpet layer at the A. G. Marion Carpet Cleaning Works.","1952, page 8: Arthur W. and Mabel R. Arndt, 226 North Farragut. He was a mechanic at the same company.","1952, the same page: Janet M. Arndt, 226 North Farragut, office secretary at the County Probation Department.","The pages list other people who may be living, so we don't show them."],['10','11','5'])
for i in('10','11','5'):F['E'][i][1]+=k
def add(t,i,x):
    r=next(r for r in F[t] if str(r[0])==i);r[4]+=' '+x
add('P','10',"By 1948 he was laying carpet for a carpet cleaning company, and in 1952 he was its mechanic.")
add('P','5',"In 1952 she was an office secretary at the county probation department.")
add('P','16',"By 1919 he had 100 acres and a telephone.")
add('KP','k98',"We don't know his parents. One guess is Benjamin Posey and Rachel Williamson of Henderson County, North Carolina, who married in 1802 by a local history. In 1850 John had a small Benjamin and a baby Rachel, and a Sarah Williamson lived next door. No page names a son John.")
add('KP','k202',"A Peter Y. Crow of Rabun County drew a lot in the Cherokee land lottery of the early 1830s. He may be the same man.")
save()
