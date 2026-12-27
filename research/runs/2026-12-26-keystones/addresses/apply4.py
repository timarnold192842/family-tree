"Homes and other exact addresses on the Places map. Run once, December 26, 2026."
import json
p='data/land.json';raw=open(p,encoding='utf-8').read()
S=lambda id,n,f,lon,lat,ps,y,near,x,adr:dict(id=id,k='House',n=n,f=f,at=[lon,lat],p=ps,y=y,near=near,x=x,adr=adr)
new=[
S('cleo','4107 Cleo Avenue, Chattanooga','l',-85.290029,34.996435,['k12','k13'],[1967,1967],0,"Robert and Mallie Lee's home when he died in December 1967. It's on his death certificate and in his obituary. Today's maps spell it Clio Avenue.",'4107 Clio Ave, Chattanooga, TN 37407'),
S('vance','2100 Vance Avenue, Chattanooga','l',-85.274499,35.029721,['k12'],[1967,1967],0,"The newspaper gave this as Robert Lee's address the day after he died. His death certificate and obituary say Cleo Avenue, so it may be a mistake.",'2100 Vance Ave, Chattanooga, TN'),
S('jail','The county jail, Chattanooga','l',-85.307539,35.04927,['k12'],[1967,1967],0,"Robert Lee died here, at 609 Walnut Street, on the night of December 30, 1967. We haven't checked whether today's building is the same one.",'609 Walnut St, Chattanooga, TN 37402'),
S('fillmore','153 Fillmore, Bay City','a',-83.863885,43.602282,['22'],[1979,1979],0,"Ernest Grigg's home before he went into a nursing home in 1979, the year he died at 103. The paper says only \"153 Fillmore.\" Today it's Fillmore Place.",'153 Fillmore Pl, Bay City, MI 48708'),
S('colonial','Colonial Rest Home, Bay City','a',-83.956133,43.602428,['22'],[1979,1979],0,"Ernest Grigg died here, at 2396 Midland Road, on August 3, 1979. He was 103, and still played the harmonica and concertina now and then.",'2396 E Midland Rd, Bay City, MI 48706'),
S('saginawrd','22 Westside Saginaw Road, Bay City','a',-83.921837,43.579036,['10','11'],[1972,1972],0,"Arthur and Mabel Arndt's home when she died in May 1972. She had lived in Bay City most of her life, and spent her last few winters in Florida.",'22 Westside Saginaw Rd, Bay City, MI 48706'),
S('tree','5392 S.W. Tree Street, Lake Oswego','k',-122.731892,45.394335,['k4','k5'],[1972,1972],0,"Stig and Britta Annestrand's home in 1972, when he applied to be a citizen. Two neighbors on the street were his witnesses.",'5392 Tree St, Lake Oswego, OR 97035'),
S('feldberg','Feldbergstrasse 29, Frankfurt','c',8.662552,50.122061,['14','15'],[1955,1955],1,"Friedrich Fischer died at home here on January 24, 1955. The numbers may have changed since.",'Feldbergstraße 29, 60323 Frankfurt am Main'),
S('rossdorfer','Rossdorfer Strasse 5, Frankfurt','c',8.706116,50.123263,['30'],[1901,1901],1,"Georg Jacob Marx lived here when he married Ernestine Krebs in June 1901. The street is in Bornheim. The numbers may have changed since.",'Roßdorfer Straße 5, 60385 Frankfurt am Main'),
S('vilbeler','Vilbeler Strasse 18, Frankfurt','c',8.686307,50.116959,['62'],[1877,1877],1,"Hermann Krebs, a butcher, lived here when he married in August 1877. The pin marks the street, because we can't place the old number.",'Vilbeler Straße, 60313 Frankfurt am Main'),
S('linden','Lindenstrasse 38, Teltow','c',13.265724,52.401334,['48'],[1883,1883],1,"Friedrich Undeutsch, the master butcher, lived here in 1883, the year he died. The pin marks today's Lindenstrasse. We haven't checked that it's the same street.",'Lindenstraße, 14513 Teltow')]
b=json.loads(raw);assert not {s['id'] for s in b['spots']}&{s['id'] for s in new}
i=raw.index('"lost"');j=raw.rindex(']',0,i);k=raw.rindex('}',0,j)+1
lead=raw[raw.rindex('\n',0,raw.rindex('{"id"',0,k)):raw.rindex('{"id"',0,k)] if '{"id"' in raw[:k] else '\n  '
out=raw[:k]+''.join(','+lead+json.dumps(s,ensure_ascii=False) for s in new)+raw[k:]
c=json.loads(out);assert c['spots']==b['spots']+new and c['lost']==b['lost'] and c['groups']==b['groups']
open(p,'w',encoding='utf-8').write(out);print(len(c['spots']))
