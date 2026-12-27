"A printed page for the Griggs' wedding of 1811, and the St Dennis cross. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-27-open-ends/cornwall/';k=free_keys(1)[0]
record(k,'1811-07-27-marriage-robert-grigg-ann-coad','1811-07-27','Robert Grigg marries Ann Coad','Marriage record',
"The printed marriage register of St Stephen in Brannel has \"Robert Grigg, of Dennis, & Ann Coad\" on July 27, 1811. Dennis is St Dennis, the next parish. Their son Robert was baptized there the following June.",
[176,177],'St Stephen in Brannel, Cornwall','W. P. W. Phillimore, editor, Cornwall Parish Registers: Marriages, volume 10, St Stephen in Brannel, page 69. Internet Archive','https://archive.org/details/cornwallparishr01rowegoog/page/n81',
[(D+'1811-st-stephen-brannel-robert-grigg-ann-coad-marriage-crop.jpg',0,0,1,1)],[('Robert and Ann','He was "of Dennis."',0,.02,.42,.99,.8)],
unsure="This is a printed copy of the register, made about 1900, not the page they signed.",original='Robert Grigg, of Dennis, & Ann Coad ... 27 July 1811',width=1900,licence='Printed about 1906. Public domain.',publisher='Internet Archive')
for i in('176','177'):F['E'][i][1]+=k
def note(i,x,y):
    r=next(r for r in F['P'] if r[0]==i);assert x in r[4],(i,x);r[4]=r[4].replace(x,y)
note(354,"The wedding was entered in two parish registers, his and hers.","It was entered in two parish registers. The printed marriages of St Stephen, his parish, don't have it, so only the banns were probably read there.")
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();per=json.loads(raw)
Image.open(D+'1890-st-dennis-churchyard-cross-plate-5.jpg').convert('RGB').save('capture/period/1887-st-dennis-churchyard-cross.jpg',quality=86)
per.append(dict(file='1887-st-dennis-churchyard-cross.jpg',date='1887',title='The old cross in St Dennis churchyard',kind='Drawing',text="Four sides of the stone cross that stands in the churchyard at St Dennis. Arthur Langdon drew it in February 1887 and measured it at more than ten feet high. The church is on a hill, inside a much older earthwork. Several generations of Griggs are buried here.",people=[88,176,177,352,353],place='St Dennis, Cornwall, England',source='Journal of the Royal Institution of Cornwall, volume 10, plate 5. Internet Archive',url='https://archive.org/details/journalofroyalin10189091roya/page/n99/mode/1up',licence='Printed about 1890. Public domain.',regions=[],original='',english='',unsure=''))
lay=dict(indent=1) if raw[:300].count('\n')>=2 else {}
open(P,'w',encoding='utf-8').write(json.dumps(per,ensure_ascii=False,**lay)+('\n' if raw.endswith('\n') else ''))
save()
