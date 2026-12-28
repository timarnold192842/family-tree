"Fixes to captions and small trees from the claim checker. Run once, after apply7."
import json
P='capture/period/period.json';raw=open(P,encoding='utf-8').read();p=json.loads(raw)
def c(f,*xy,drop=()):
    m=[x for x in p if x['file']==f];assert len(m)==1,f;m=m[0]
    for x,y in xy:
        assert m['text'].count(x)==1,(f,x,m['text']);m['text']=m['text'].replace(x,y)
    m['people']=[k for k in m['people'] if str(k) not in drop]
c('2006-cave-spring-school-for-the-deaf.jpg',("The photographer says the building dates from 1846; the picture is from 2006. Mary was past 30 by then, and we have no sign she ever went to school.","The marker says it began in 1846, with four pupils in a log cabin, and got a brick building soon after. The picture is from 2006. Mary was already past 30 when the school opened, and we have no sign she ever went."))
c('1909-porto-alegre-insurance-office.jpg',("A life insurance office in Porto Alegre, about 1909.","A life insurance office, about 1909. The Library of Congress says it's in Porto Alegre, but hasn't checked the place or the date."))
c('1870-baltimore-harbor-stereo.jpg',("Mathilde Pommranning's ship came in to this port in June 1890, 20 years later.","Mathilde Pommranning, who may be our Matilda, landed at this port in June 1890, 20 years later."),drop=('38','39'))
c('1941-heard-county-georgia-sawmill.jpg',("John Lee was logging for a sawmill farther north in 1910, when Albert was a baby.","John Lee, probably Homer's father, was logging for a sawmill farther north in 1910, not long after Albert was born."))
c('1701-hohberg-land-register-office.jpg',("Johann Zisch had his house and fields written into Pausa's town book in much the same way.","In 1715 Johann Zisch handed over his half of a house and his fields to his children, and it was all written into Pausa's town book."))
c('1671-ostade-shoemaker.jpg',("Hans Zisch the elder paid 15 gulden for his son to learn the same trade in Pausa.","Hans Zisch the elder, of Pausa, paid 15 gulden for his son to learn the same trade."))
c('1701-hohberg-sick-woman.jpg',("In Pausa in the 1670s, Rebecca Hase asked her husband from her sickbed not to forsake their two youngest.","In Pausa, some time before March 1678, Rebecca Hase begged her husband in her last illness not to forsake their two youngest."))
c('1600s-bloemaert-goats.jpg',("Two goats graze beside a goatherd in a Dutch print of the 1600s.","Two goats and a resting goatherd, in a Dutch print of the 1600s."))
c('1560-van-der-borcht-peasant-wedding.jpg',("beer comes straight from the barrel","a jug is being filled straight from the barrel"),("her guardian paid for a barrel too","her guardian paid for a barrel of beer"))
open(P,'w',encoding='utf-8').write(json.dumps(p,ensure_ascii=False,**(dict(indent=1) if raw[:300].count('\n')>=2 else {}))+('\n' if raw.endswith('\n') else ''))
q='data/story_trees.json';T=json.load(open(q,encoding='utf-8'))
T['1985']={'k':[{'n':'John Lee','id':'k48','w':'Celia','wid':'k49','x':'she died in 1901','k':[{'n':'Grady','x':'Albert was living with him in 1920'},{'n':'Etta','x':'their father was living with her in 1920'},{'n':'Homer','id':'k24','q':1,'x':'the baby of the eight. Died in 1985'},{'n':'five more'}]},{'n':'John Lee','id':'k48','w':'Fannie','x':'probably the same John, married again','k':[{'n':'Albert','q':1,'x':"born about 1909. John's son, very likely, by Fannie or another second wife"}]}]}
a=T['1868']['k'][0]['k'][1]['k'][1]['k'];assert a[0]['n']=='a first child';a[0]={'n':'an earlier child','x':"hers, not Adolph's. We don't know the father"}
a=T['1870a']['k'][0]['k'];assert a.pop()['n']=='a fourth child';a.insert(0,{'n':'Lara','q':1,'x':'15 in 1870'})
T['1630']['k'][0]['x']='probably Jobst Undeutsch the miller, but no page says so'
open(q,'w',encoding='utf-8').write('{\n'+',\n'.join(f' "{k}": '+json.dumps(v,ensure_ascii=False) for k,v in T.items())+'\n}\n')
