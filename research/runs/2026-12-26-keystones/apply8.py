"Photos: Tim's grandparents from yearbooks, places from three photo helpers, a 1929 directory. Run once, December 26, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
B='research/runs/2026-12-26-keystones/'
r={str(p[0]):p for p in F['P']+F['KP']};pid=lambda k:int(k) if k.isdigit() else k
Pj={d:{x['file']:x for x in json.load(open(B+d+'/photos.json'))} for d in('photos-america','photos-europe','photos-south')}
K=iter(free_keys(60))
def ev(i,k):
    e=F['E'].setdefault(i,[2,''])
    if k not in e[1]:e[1]+=k
YB="No rights statement on the Internet Archive item. We found no copyright notice in the book, so we read it as public domain in the United States (published before 1978 with no notice)."
def rec(f,kind,who,text=None,lic=None,unsure='',box=(0,0,1,1),d='photos-america',W=1100,id=None):
    x=Pj[d][f];k=next(K);src=x['archive'] if d=='photos-america' else x['maker']+', p. 66. Internet Archive'
    record(k,id or f[:-4],x['date'],x['title'],kind,text or x['caption'],[pid(i) for i in who],x['place'],src,x['url'],[(B+d+'/'+f,*box)],width=W,licence=lic or x['licence'],publisher='Internet Archive',unsure=unsure)
    for i in who:ev(i,k)
for f in('1949-valparaiso-norman-arnold-freshman-team','1950-valparaiso-norman-arnold-halfback','1951-valparaiso-norman-arnold-portrait','1953-valparaiso-norman-arnold-baseball','1953-valparaiso-norman-arnold-senior'):rec(f+'.jpg','Photograph',['4'],lic=YB,W=900)
rec('1948-cincinnati-william-undeutsch-graduate.jpg','Photograph',['6'],"William at 22, among the 1948 graduates of the University of Cincinnati: \"Undeutsch, William, Lib. Arts, B.S., Hamilton, Ohio.\" The book lists him in two honor societies, Phi Eta Sigma and Phi Lambda Upsilon, the one for chemistry. The fold of the book cuts off the left edge.",YB,W=900)
rec('1952-bay-city-janet-arndt-womens-league.jpg','Photograph',['5'],lic=YB,W=900)
rec('1908-rising-fawn-slaton-powell-land-page-66-crop.jpg','Book page',['k54','k52'],"A state geologist looking for iron ore wrote down who owned each piece of land: the Slaton property, lot 286, and next to it lot 291, \"owned by Sevier Powell.\" The line above names John Slaton. Callie Slaton's and Edward Powell's families were next-door neighbors in 1910.",unsure="Probably our John C. Slaton. Sevier Powell may be our Pete S. Powell, whose middle name we don't know. The Dade County deeds for lots 286 and 291 would settle it.",d='photos-south',W=1500)
k=next(K)
record(k,'1929-directory-john-and-alma-arnold','1929','John and Alma at 506 South Euclid','City directory',"The Bay City directory lists \"Arnold John G (Alma B A) carp h506 S Euclid av.\" That is John, a carpenter, with his wife Alma. The h means he was head of the house there. The other John G. Arnold, just above, was a baker.",[8,9],'Bay City, Michigan','Bay City Directory, 1929, page 69. Public Libraries of Saginaw, Internet Archive','https://archive.org/details/bay-city-city-directory-1929',[(B+'photos-america/pages/1929-directory-john-g-arnold-page-69.jpg',.08,.74,.46,.885)],width=1500,licence='Published 1929, public domain in the United States.',publisher='Internet Archive');ev('8',k);ev('9',k)
k=next(K)
record(k,'1929-directory-ernest-grigg','1929','Ernest Grigg on Fillmore','City directory',"The Bay City directory lists \"Grigg Ernest E lab r153 Filmore\": a laborer, living at 153 Fillmore. Emma Grigg, at the same address, was a finisher at the Wolverine Knitting Mills. Ernest still had this address when he died, 50 years later.",[22],'Bay City, Michigan','Bay City Directory, 1929, page 171. Public Libraries of Saginaw, Internet Archive','https://archive.org/details/bay-city-city-directory-1929',[(B+'photos-america/pages/1929-directory-ernest-grigg-page-171.jpg',.45,.275,.79,.39)],width=1500,licence='Published 1929, public domain in the United States.',publisher='Internet Archive');ev('22',k)
r['8'][4]+=" In 1929 he and Alma lived at 506 South Euclid Avenue in Bay City."
r['4'][4]=r['4'][4].replace("He played for Valparaiso's unbeaten 1950 football team,","He played for Valparaiso's unbeaten 1950 football team, and baseball too,")
r['5'][4]=r['5'][4].replace("Married Norman in June 1953.","She was at Bay City Junior College in 1951 and 1952, where she helped run the Women's League. Married Norman in June 1953.")
r['6'][4]+=" He graduated from the University of Cincinnati in 1948."
r['10'][4]+=" In 1929 he worked at Schmidt Tire Shop on North Water Street, by a typed copy of the city directory."
r['22'][4]=r['22'][4].replace("He married Emma Kleinert,","By 1929 he lived at 153 Fillmore in Bay City, and it was still his home 50 years later. He married Emma Kleinert,")
r['k54'][4]+=" In 1908 a state report on iron ore named the land of a John Slaton near Rising Fawn, beside a Powell's. That's probably him."
r['k52'][4]+=" In 1908 a Sevier Powell owned the lot beside John Slaton's near Rising Fawn. That may be him, since we don't know what the S stood for."
assert 'baseball' in r['4'][4] and 'Junior College' in r['5'][4] and '50 years later' in r['22'][4]
save()
# places
skip={'2022-pausa-museum-board-five-mills.jpg','1911-teltow-lindenstrasse-house.jpg','1896-frankenlust-faces.jpg','1908-rising-fawn-slaton-powell-land-page-66.jpg','1908-rising-fawn-slaton-powell-land-page-66-crop.jpg','1908-wildwood-ore-strippings-lookout-mountain.jpg'}
own={x['file'] for x in R};pf='capture/period/period.json';raw=open(pf,encoding='utf-8').read();per=json.loads(raw);have={x['file'] for x in per};n=0
for d,xs in Pj.items():
    for f,x in xs.items():
        if f in skip or f in own or f in have or '-whole' in f or not x['may_show']:continue
        im=Image.open(B+d+'/'+f).convert('RGB');im.thumbnail((2000,2000),Image.LANCZOS);im.save('capture/period/'+f,quality=84)
        t=x['caption']
        if f=='1929-bay-city-schmidt-tire-shop.jpg':t="An advertisement for Schmidt Tire Shop, 913 N. Water Street, Bay City. By a typed copy of the same directory, Arthur W. Arndt was a serviceman there."
        per.append(dict(file=f,date=x['date'],title=x['title'],kind='Map' if 'map' in f or 'addition' in f else 'Drawing' if any(w in f for w in('1628','1858','1865','1810','1868')) else 'Photograph',text=t,people=[pid(i) for i in x['people']],place=x['place'],source=', '.join(w for w in(x.get('maker',''),x.get('archive','')) if w),url=x['url'],licence=x['licence'],regions=[],original='',english='',unsure=''));n+=1
open(pf,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else ''))
print('places',n)
# map
edit('data/land.json',('"p": ["22"], "y": [1979, 1979], "near": 0, "x": "Ernest Grigg\'s home before','"p": ["22"], "y": [1929, 1979], "near": 0, "x": "Ernest Grigg\'s home from 1929 at the latest until just before'),
 ('  {"id": "fillmore",','  {"id": "euclid", "k": "House", "n": "506 South Euclid, Bay City", "f": "a", "at": [-83.915440, 43.597336], "p": ["8", "9"], "y": [1929, 1929], "near": 0, "x": "John and Alma Arnold\'s home, by the 1929 city directory. He was a carpenter. Their son Norman was born two years later. We haven\'t checked whether today\'s house is the same one.", "adr": "506 S Euclid Ave, Bay City, MI 48706"},\n  {"id": "fillmore",'))
# faces in the circle
for i,f,b in(('4','1953-valparaiso-norman-arnold-senior',(.1,.03,.9)),('5','1952-bay-city-janet-arndt-womens-league',(.0,.0,.62))):
    im=Image.open(B+'photos-america/'+f+'.jpg').convert('RGB');w,h=im.size;s=int((b[2]-b[0])*w);x,y=int(b[0]*w),int(b[1]*h);im.crop((x,y,x+s,y+s)).resize((480,480),Image.LANCZOS).save(f'static/photos/{i}.jpg',quality=87)
