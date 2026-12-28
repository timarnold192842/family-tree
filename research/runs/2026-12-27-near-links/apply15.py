"Arthur and Mabel Arndt's earlier homes, from six city directories read as page images. Run once, after apply14."
import json,re,sys;sys.path.insert(0,'scripts')
from records import *
k=free_keys(1)[0]
card(k,'Bay City directories, 1929 to 1946: Arthur W. Arndt','R. L. Polk and Company, on the Internet Archive','1929, 1931, 1937, 1940, 1942 and 1946','https://archive.org/details/bay-city-directory-1931/page/n67/mode/1up',["1929: Arthur W., serviceman at Schmidt Tire Shop, living at 610 North Van Buren.","1931: Arthur W. and Mabel R., 516 Fitzhugh. He was a repairman at the same shop.","1937: Arthur W. and Mabel R., 609 15th. He was a carpet cleaner at the A. G. Marion Carpet Cleaning Works.","1940: the same couple, and the same work, at 315 Fraser. They were still there in 1942 and 1946, when he's down as a laborer.","The pages list other people too, so we don't show them."],['10','11'])
for r in F['P']:
    if r[0]==10:
        a="In 1929 he worked at Schmidt Tire Shop on North Water Street, by a typed copy of the city directory. By 1948 he was laying carpet for a carpet cleaning company, and in 1952 he was its mechanic."
        assert a in r[4];r[4]=r[4].replace(a,"In 1929 he worked at Schmidt Tire Shop on North Water Street, and in 1931 he was its repairman. By 1937 he was cleaning carpets for a carpet cleaning company. In 1948 he was laying them, and in 1952 he was its mechanic.")
F['E']['10'][1]+=k
save()
p='data/land.json';t=open(p,encoding='utf-8').read();L=json.loads(t);S={s['id']:s for s in L['spots']}
def H(id,n,lat,lon,p,y,x,adr):L['spots'].append(dict(id=id,k='House',n=n,f='a',at=[lon,lat],p=p,y=y,near=0,x=x,adr=adr,src=[k]))
H('vanburen','610 North Van Buren, Bay City',43.595627,-83.881549,['10'],[1929,1929],"Arthur Arndt lived here in 1929, the year before he married Mabel Grigg. He worked at Schmidt Tire Shop.",'610 N Van Buren St, Bay City, MI 48708')
H('fitzhugh','516 Fitzhugh, Bay City',43.585614,-83.888664,['10','11'],[1931,1931],"The first home we have for Arthur and Mabel Arndt after they married in 1930.",'516 Fitzhugh St, Bay City, MI 48708')
H('fifteenth','609 15th Street, Bay City',43.586825,-83.888393,['10','11'],[1937,1937],"Arthur and Mabel Arndt's home in 1937. He was cleaning carpets for a living by then.",'609 15th St, Bay City, MI 48708')
H('fraser315','315 Fraser Street, Bay City',43.587558,-83.889477,['10','11'],[1940,1946],"Arthur and Mabel Arndt's home from 1940, if not sooner, to at least 1946. Mabel's grandparents, William and Martha Grigg, had lived at number 308 until they died in 1929.",'315 Fraser St, Bay City, MI 48708')
S['tireshop'].update(y=[1929,1931],x="Where Arthur Arndt worked. The city directory has him here as a serviceman in 1929 and a repairman in 1931. The street number comes from the shop's advertisement.",src=[k,'1929-bay-city-schmidt-tire-shop'])
D=lambda x:json.dumps(x,ensure_ascii=False);i=t.index('"spots": [')
open(p,'w',encoding='utf-8').write(t[:i]+'"spots": [\n  '+',\n  '.join(map(D,L['spots']))+'\n ],\n "lost": [\n  '+',\n  '.join(map(D,L['lost']))+'\n ]\n}\n')
