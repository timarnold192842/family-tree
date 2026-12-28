"Houses: corrections from the claim checker. Run once, after apply13."
import json
p='data/land.json';t=open(p,encoding='utf-8').read();L=json.loads(t);S={s['id']:s for s in L['spots']};O={l['n']:l for l in L['lost']}
S['euclid'].update(x="John and Alma Arnold's home by 1929. He was a carpenter. Their son Norman was born about two years later. John died in 1937. Alma was still here in 1940, a widow, with Norman. She was very probably here in 1950 too, married again.",src=['1929-directory-john-and-alma-arnold','1937-08-09-death-john-g-arnold','1940-04-03-census-bangor-arnold','ᓳ'])
S['tireshop'].update(y=[1929,1929],x="Where Arthur Arndt worked. A typed copy of the 1929 city directory has him here. The street number comes from the shop's advertisement.",src=['ᓮ','1929-bay-city-schmidt-tire-shop'])
S['fraser'].update(x="William and Martha Grigg both have this address on their death certificates. He died in January 1929, and she died nine months later. The 1929 city directory lists them here too, with a Mabel Grigg. She's probably their granddaughter, our Mabel.",src=S['fraser']['src']+['1929-directory-ernest-grigg'])
S['cleo']['src'].append('1968-01-02-obituary-robert-lee')
S['vance'].update(x="One newspaper gave this as Robert Lee's address the day after he died, and the other said only Vance Avenue. His death certificate and obituary say Cleo Avenue, so it may be a mistake.",src=['1967-12-31-robert-lee-county-jail','1967-12-31-times-robert-lee-county-jail'])
S['scenic']['x']="Robert and Mallie Lee and their six children lived along this road, on top of the mountain, in 1950. The census taker was heading south, and seems to have put their house two-fifths of a mile along, on the left. We don't know from where, so the pin only marks the New Salem area."
S['behren']['x']+=" We don't know where Charlotte was living."
S['w99']['x']="Anton and Amelia Werstler were here by 1910, and still renting in 1920. Anton was a hired man for a private family in 1910, and a gardener for one in 1920. Their son William gave this as his home when he registered for the draft in 1918."
S['charles']['x']+=" The census says only \"Charles.\" The pin is on today's West Charles Street."
O['Jägerstrasse 18, Gross-Lichterfelde']['x']="Rosina, the widow of Friedrich Undeutsch, lived here in 1906, when their son Hermann married. By the family's online tree, she was his second wife. It's part of Berlin now."
O['House 395, Deutschkreutz'].update(p=['54','55','27','26'],y=[1873,1895],d=['1873-08-25-baptism-theresia-pultz','1895-05-06-baptism-theresia-boehm'],x="Michael Pultz and his wife, Theresia Salzer, lived here in 1873, when their daughter Teréz was born. She was very probably our Theresia. In 1895 Theresia and Stefan Böhm were living here. A cadastral map of Németkeresztúr would show where it stood.")
O['House 661, Eichsfeld street, Fulda'].update(d=['1854-family-book-fischer-house-661','1874-10-fire-house-661-fulda'],x="The Fischers' house, sold in a bankruptcy sale in 1853. It burned almost to the ground in the fire of October 1874. An old house plan of Fulda would place it.")
O['Two farms at Carbean, Cornwall'].update(d='1819-02-27-will-robert-grigg',x="Robert Grigg leased both. In his 1819 will he left them in equal shares to two of his four sons, Robert and Isaac. The tithe map would show the fields.")
O['House 601, Champaign']['x']="Clarence and Daisy Stipes and their two children in 1910. Our copy of the page is cut, and the street name is missing."
for n,d in(('The Lars Ols farm, Örängarna',['1910-12-31-census-hedemora-jansson','ζ']),('The farm at Ytternora, Husby',['ա','բ']),('The farm at Bergsgärde, Husby',['L','θ']),('The farm at Östra Guttebol, Rudskoga',['դ','ե'])):O[n]['d']=d
D=lambda x:json.dumps(x,ensure_ascii=False);i=t.index('"spots": [')
open(p,'w',encoding='utf-8').write(t[:i].replace("and 'd' is one record.","and 'd' is one record, or a list of them.")+'"spots": [\n  '+',\n  '.join(map(D,L['spots']))+'\n ],\n "lost": [\n  '+',\n  '.join(map(D,L['lost']))+'\n ]\n}\n')
def edit(p,a,b):
    s=open(p,encoding='utf-8').read();assert s.count(a)==1,(p,s.count(a),a);open(p,'w',encoding='utf-8').write(s.replace(a,b))
edit('capture/records/records.json','Ernest still had this address when he died, 50 years later.','His obituary, 50 years later, says he used to live at 153 Fillmore.')
