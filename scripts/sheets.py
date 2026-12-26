# The list of map sheets. Each is one 1920x992 capture: name -> (source, centre lon, lat, metres per pixel)
import math,json,sys
R=20037508.342789
X=lambda o:o*R/180
Y=lambda a:math.log(math.tan(math.pi/4+math.radians(a)/2))*6378137
SH={ # source, x-left, y-bottom (Web Mercator, km), metres per pixel. Every sheet is 1520x784 px.
'r-europe-s':('gebco',-750,5700,2000),'r-europe-n':('gebco',-750,7268,2000),'r-lakes':('gebco',-9990,4420,1400),
'r-ger-s':('gebco',780,6100,700),'r-ger-n':('gebco',780,6648,700),'r-cornwall':('gebco',-980,6370,500),'r-michigan':('gebco',-9750,5080,700),'r-pomerania':('gebco',1700,6850,500),
}
def add(src,**k):
    for n,(o,a,u) in k.items(): SH[n.replace('_','-')]=(src,round(X(o)/1000-.76*u,1),round(Y(a)/1000-.392*u,1),u)
add('top',franconia=(10.72,49.22,55),neuendettelsau=(10.775,49.322,9),schwaningen=(10.61,49.062,9),vogtland=(12.0,50.62,45),weida=(12.02,50.585,9),thuringia=(11.55,51.12,90),schkoelen=(11.8209,51.0418,5),erfurt=(11.03,50.985,6),gotha=(10.70,50.948,7),leuna=(12.02,51.319,7),berlin=(13.35,52.465,20),berlin_c=(13.383,52.515,7),tempelhof=(13.39,52.482,6),frankfurt=(8.68,50.14,22),bornheim=(8.70,50.127,5),taunus=(8.6,49.98,85),cornwall=(-4.85,50.35,55),stdennis=(-4.885,50.372,9),deutschkreutz=(16.63,47.6,12),uckermark=(13.6,53.46,24),neustettin=(16.75,53.82,60),briesen=(18.95,53.22,48),husby=(16.0,60.39,16),middlesex=(-81.45,42.85,42))
add('usgs',baycounty=(-83.95,43.62,45),baycity=(-83.905,43.592,10),hamilton=(-84.56,39.40,11),columbus=(-83.0,40.05,22),newyork=(-73.98,40.68,16),portland=(-122.66,45.52,18),farm_street=(-83.9285,43.5935,2))
add('air',farm_air=(-83.9285,43.5935,2))
add('gebco',r_georgia=(-85.0,34.2,700),r_carolina=(-76.0,34.2,700),r_texas=(-97.6,30.4,700),r_sweden=(15.2,59.6,500))
add('usgs',dade=(-85.5,34.75,30),polk=(-85.15,34.05,40),chattanooga=(-85.28,35.04,24),pickens=(-82.72,34.88,40))
add('top',dalarna=(16.02,60.3,60),gullspang=(14.15,58.92,120))
W,H=1520,784
def box(k):
    s,x,y,u=SH[k];x*=1000;y*=1000;return x,y,x+W*u,y+H*u
def url(k):
    s=SH[k][0];b=','.join(f'{v:.0f}' for v in box(k))
    w='?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&STYLES&CRS=EPSG:3857&WIDTH=1520&HEIGHT=784&BBOX='+b
    e=f'?bbox={b}&bboxSR=3857&imageSR=3857&size=1520,784&f=image&format='
    return {'gebco':'https://wms.gebco.net/mapserv'+w+'&LAYERS=GEBCO_LATEST&FORMAT=image/png','top':'https://sgx.geodatenzentrum.de/wms_topplus_open'+w+'&LAYERS=web&FORMAT=image/png','usgs':'https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/export'+e+'png','air':'https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPPlus/ImageServer/exportImage'+e+'jpg'}[s]
if __name__=='__main__':
    for k in SH: print(k,','.join(f'{v:.0f}' for v in box(k)),url(k)[:60] if k in('r-europe-s','franconia','baycity','farm-air') else '')
    print(url('franconia'))
