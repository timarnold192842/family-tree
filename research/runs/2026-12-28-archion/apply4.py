"Fixes from claims-2. Run once."
import sys,json;sys.path.insert(0,'scripts')
from records import *
from records import _j
C=json.load(open('research/runs/2026-12-28-archion/claims-2/claims.json'));P_,wp=_j('data/parishes.json')
rec={r['file'][:-4]:r for r in R};row=lambda i:next(x for x in F['P'] if str(x[0])==i);G=F['GR']
def sub(o,k,a,b):assert o[k].count(a)==1,(a,o[k].count(a));o[k]=o[k].replace(a,b)
import re
cl=lambda n:re.sub(r'\s*\[Add .*\]$','',C[n]['replace_with'])
for n,i,s in((0,'84','ъ'),(1,'85','ъ'),(2,'86','ᓟ'),(3,'87','ᓟ')):
    sub(G[i],1,C[n]['now'],cl(n))
    if s not in F['E'][i][1]:F['E'][i][1]+=s
F['TR']['43']['b']='Poland'
sub(row('87'),4,C[8]['now'],cl(8));sub(row('85'),4,C[9]['now'],cl(9))
sub(rec['1828-10-19-baptism-susanna-maschke'],'unsure',C[10]['now'],cl(10));sub(rec['1826-04-14-baptism-michael-zoellmann'],'unsure',C[11]['now'],cl(11))
k=rec['1837-11-15-birth-gottfried-kleinert']
sub(k,'original','Ort: Zanszucker[?] Colonie.','Ort: Zakrzewker Colonie. Tag der Taufe: do [19. November].');sub(k,'english','Place: Zanszucker[?] Colony. Baptized Gottfried.','Place: Zakrzewke Colony. Baptized November 19 as Gottfried.')
sub(k,'unsure',C[13]['now'],cl(13))
k['text']+=" Five entries further down the same page is a child of Michael and Elisabeth Schauer of Zakrzewke, and Frederick's wife was a Schauer."
sub(row('92'),4,C[14]['now'],cl(14))
sub(G['92'],1,C[15]['now'],cl(15))
G['93'][1]+=" The village isn't the one in the tree. A Schauer family lived there, and Frederick's wife was a Schauer."
F['E']['92'][0]=F['E']['93'][0]=2
z=next(x for x in P_ if x['id']=='zion-bay-city');sub(z,'note',C[17]['now'],cl(17))
for x in P_:
    if x['id']=='vandsburg':
        for y in x['people']:y['date']='1837-11-19'
s=next(x for x in S if x['key']=='ᔙ');h=[j for j,t in enumerate(s['facts']) if C[18]['now'] in t];assert len(h)==1;s['facts'][h[0]]=s['facts'][h[0]].replace(C[18]['now'],cl(18))
save();wp(P_)
edit('src/old/page.html',*[(C[n]['now'],cl(n)) for n in(5,6,7)])
edit('ancestry-research-instructions.md',(C[19]['now'],cl(19)),("both at Vandsburg.","both at Vandsburg. Look at Zakrzewke first: a Schauer couple lived there in 1837."))
print('ok')
