"Corrections from the 'others' transcriptions. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
for s in S:
    if 'Newinger' in s['name']:
        s['name']=s['name'].replace('Newinger','Neumeyer');s['unsure']=(s.get('unsure') or '').replace('Our file calls her Newinger. Both','We first read her surname as Newinger. But both')
        s['facts']=[x.replace('Newinger','Neumeyer') for x in s['facts']];print(s['key'],s['name'],s['facts'],s.get('title'))
        if s.get('title'):s['title']=s['title'].replace('Newinger','Neumeyer')
for k,v in F['Q'].items():
    if 'Newinger' in v[0]:v[0]=v[0].replace('Newinger','Neumeyer')
def rep(f,k,a,b):
    r=next(r for r in R if r['file']==f);assert r[k].count(a)==1,(f,k,r[k].count(a),a);r[k]=r[k].replace(a,b)
rep('1954-04-23-death-certificate-louisa-smith.jpg','text','A daughter, Mrs. J. M. Lindsey, gave the facts',"Mrs. J. M. Lindsey gave the facts. The page doesn't say how they were related, and Lindsey was the name Louisa was born with")
save()
