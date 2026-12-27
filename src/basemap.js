// The ground under the Places map: our own cut of OpenStreetMap (tools/basemap/cut.mjs) over tinted relief.
// Tiles sit in script files and are pulled in when needed, so it works from a web page and from a plain folder.
(()=>{
const M=window.maplibregl,A=window.ATLAS;if(!M||!A)return;
const tiles={},wait={},have=new Set(window.BASEMAP_FILES||[]);
window.BASEMAP=(g,t)=>Object.assign(tiles,t);
const load=g=>wait[g]??=new Promise(ok=>{const s=document.createElement('script');s.src='basemap/'+g+'.js';s.onload=s.onerror=()=>{s.remove();ok()};document.head.append(s)});
const tileFile=(z,x,y)=>z<6?'world':z<10?`${x>>(z-6)}-${y>>(z-6)}`:`d${x>>(z-8)}-${y>>(z-8)}`; // same rule as key() in cut.mjs
const unzip=async b=>{const u=Uint8Array.from(atob(b),c=>c.charCodeAt(0));return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()};
M.addProtocol('fam',async p=>{const[z,x,y]=p.url.slice(6).split('/').map(Number),id=`${z}/${x}/${y}`,g=tileFile(z,x,y);if(!tiles[id]&&have.has(g))await load(g);
  if(tiles[id])return{data:await unzip(tiles[id])};throw Error('no tile '+id)}); // a missing tile makes the map keep the one above it
// pictures come wrapped in scripts too: a page opened from a folder may not fetch image files
const pics={};window.BASEPIC=(n,d)=>pics[n]=d;
M.addProtocol('pic',async p=>{const n=p.url.slice(6);if(!pics[n])await load('i-'+n);if(!pics[n])throw Error('no picture '+n);return{data:Uint8Array.from(atob(pics[n]),c=>c.charCodeAt(0)).buffer}});
const INK='#4b3d28',by=(...s)=>['interpolate',['linear'],['zoom'],...s],kind=(...k)=>['in',['get','kind'],['literal',k]],is=g=>['==',['geometry-type'],g],V={type:'vector',source:'osm'};
const CAP=['Libre Caslon Text'],UI=['Figtree'],halo={'text-color':INK,'text-halo-color':'#fbf6e8','text-halo-width':1.5};
const nm=['coalesce',['get','name:en'],['get','name']],own=[...new Set(Object.values(A.places).map(p=>p[0].split(',')[0]))]; // our own places carry their own labels
const relief=A.sheets.filter(s=>s[0].startsWith('r-')),RO=u=>u>5000?[0,.62,4.5,.62,6,0]:u>1000?[3.4,0,4.4,.6,6.8,.6,8,0]:[5,0,6,.55,8,.5,10,.12];
// photos from the air, for the Satellite switch. Nothing is asked for until it is turned on. All are open services that need no account: a soft
// picture of the whole world, and sharp ones where a state or country gives them away. [id, address, zooms, west, south, east, north, credit]
// Past their own border some services send plain white, which would hide the layer below, so white that fills a good part of a tile is cut away.
M.addProtocol('air',async(p,stop)=>{const r=await fetch(p.url.slice(6),{signal:stop.signal});if(!r.ok)throw Error('no photo '+r.status);const b=await r.blob();if(!/^image/.test(b.type))throw Error('no photo');const i=await createImageBitmap(b),c=new OffscreenCanvas(i.width,i.height),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0);
  const d=x.getImageData(0,0,i.width,i.height),a=d.data,w=[];for(let q=0;q<a.length;q+=4)if(a[q]>252&&a[q+1]>252&&a[q+2]>252)w.push(q);if(w.length<a.length/4*.008)return{data:i};for(const q of w)a[q]=a[q+1]=a[q+2]=a[q+3]=0;return{data:await createImageBitmap(d)}});
const wms=(u,l)=>u+`SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=${l}&STYLES=&CRS=EPSG:3857&BBOX={bbox-epsg-3857}&WIDTH=256&HEIGHT=256&FORMAT=image/png&TRANSPARENT=TRUE`;
window.AIR=[['eox','https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',0,14,-180,-80,180,84,'EOxCloudless (modified Copernicus Sentinel data 2016), CC BY 4.0'],
 ['us','https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/tile/{z}/{y}/{x}',9,16,-125,24.4,-66.9,49.4,'USGS'],
 ['fr','https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=ORTHOIMAGERY.ORTHOPHOTOS&STYLE=normal&FORMAT=image/jpeg&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}',12,18,-5,42.4,7.5,50.2,'IGN, Licence Ouverte'],
 ['nl','https://service.pdok.nl/hwh/luchtfotorgb/wmts/v1_0/Actueel_orthoHR/EPSG:3857/{z}/{x}/{y}.jpeg',12,18,3.3,51.2,6.9,53.5,'PDOK, CC BY 4.0'],
 ['at','https://mapsneu.wien.gv.at/basemap/bmaporthofoto30cm/normal/google3857/{z}/{y}/{x}.jpeg',12,18,9.5,46.4,17.1,49,'basemap.at, CC BY 4.0'],
 ['by',wms('https://geoservices.bayern.de/od/wms/dop/v1/dop20?','by_dop20c'),13,19,8.9,47.2,13.9,50.6,'Bayerische Vermessungsverwaltung, CC BY 4.0'],
 ['he',wms('https://www.gds-srv.hessen.de/cgi-bin/lika-services/ogc-free-images.ows?','he_dop20_rgb'),15,19,7.7,49.3,10.3,51.7,'Hessian survey office (HVBG)'],
 ['th',wms('https://www.geoproxy.geoportal-th.de/geoproxy/services/DOP?','th_dop'),13,19,9.8,50.2,12.7,51.7,'© GDI-Th, CC BY 4.0'],
 ['sn',wms('https://geodienste.sachsen.de/wms_geosn_dop-rgb/guest?','sn_dop_020'),13,19,11.8,50.1,15.1,51.7,'GeoSN, dl-de/by-2-0'],
 ['bb',wms('https://isk.geobasis-bb.de/mapproxy/dop20c/service/wms?','bebb_dop20c'),13,19,11.2,51.3,14.8,53.6,'© GeoBasis-DE/LGB and © Geoportal Berlin, dl-de/by-2-0'],
 ['mv',wms('https://www.geodaten-mv.de/dienste/adv_dop?','mv_dop'),13,19,10.5,53.1,14.5,54.7,'© GeoBasis-DE/M-V, CC BY 4.0']];
window.Basemap={style:()=>({version:8,sources:{osm:{type:'vector',tiles:['fam://{z}/{x}/{y}'],minzoom:0,maxzoom:13},...Object.fromEntries(relief.map(s=>[s[0],{type:'image',url:'pic://'+s[0],coordinates:[[s[2],s[3]],[s[4],s[3]],[s[4],s[1]],[s[2],s[1]]]}]))},
 layers:[{id:'bg',type:'background',paint:{'background-color':'#9cc4c4'}},
 {...V,id:'earth',type:'fill','source-layer':'earth',filter:is('Polygon'),paint:{'fill-color':'#f1e9d2'}},
 ...relief.map(s=>({id:s[0],type:'raster',source:s[0],paint:{'raster-opacity':by(...RO(s[5])),'raster-saturation':-.12,'raster-fade-duration':200}})),
 {...V,id:'cover',type:'fill','source-layer':'landcover',filter:kind('forest'),paint:{'fill-color':'#a9bd84','fill-opacity':by(3,.16,7,.3,8,0)}},
 {...V,id:'wood',type:'fill','source-layer':'landuse',filter:kind('forest','wood'),paint:{'fill-color':'#b9cb98','fill-opacity':by(6.5,0,8,.62),'fill-antialias':false}},
 {...V,id:'green',type:'fill','source-layer':'landuse',minzoom:10,filter:kind('park','cemetery','orchard','wetland'),paint:{'fill-color':'#cbd9ab','fill-opacity':.6}},
 {...V,id:'town',type:'fill','source-layer':'landuse',filter:kind('residential','industrial'),paint:{'fill-color':'#e2cfae','fill-opacity':by(6.5,0,8,.85),'fill-antialias':false}},
 {...V,id:'water',type:'fill','source-layer':'water',filter:is('Polygon'),paint:{'fill-color':'#9cc4c4','fill-opacity':by(0,.66,5,.6,8,.95)}},
 {...V,id:'river',type:'line','source-layer':'water',filter:['all',is('LineString'),kind('river','canal')],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#83b3b6','line-width':by(5,.5,8,1.3,12,3)}},
 {...V,id:'stream',type:'line','source-layer':'water',minzoom:10,filter:['all',is('LineString'),['!',kind('river','canal')]],paint:{'line-color':'#8fbcbd','line-width':by(10,.6,13,1.4)}},
 {...V,id:'house',type:'fill','source-layer':'buildings',minzoom:13,paint:{'fill-color':'#d5bd97'}},
 {...V,id:'minor',type:'line','source-layer':'roads',minzoom:11.5,filter:kind('minor_road','other'),layout:{'line-cap':'round'},paint:{'line-color':'#fffaf0','line-width':by(12,.8,15,4,18,14)}},
 {...V,id:'major',type:'line','source-layer':'roads',minzoom:8.5,filter:kind('major_road'),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#d6ba8b','line-opacity':by(8.5,.5,11,1),'line-width':by(8,.4,11,1.2,15,5,18,16)}},
 {...V,id:'motor',type:'line','source-layer':'roads',minzoom:7.5,filter:kind('highway'),layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#cda36b','line-opacity':by(7.5,.35,10,.9),'line-width':by(7,.5,11,1.9,15,6)}},
 {...V,id:'rail',type:'line','source-layer':'roads',minzoom:10,filter:kind('rail'),paint:{'line-color':'#a08d72','line-width':1,'line-dasharray':[5,2]}},
 {...V,id:'state',type:'line','source-layer':'boundaries',minzoom:4,filter:['!',kind('country')],paint:{'line-color':'#a78f69','line-opacity':by(4,.35,8,.65),'line-width':1,'line-dasharray':[3,2]}},
 {...V,id:'land',type:'line','source-layer':'boundaries',filter:kind('country'),paint:{'line-color':'#8a6f49','line-opacity':.65,'line-width':by(2,.7,8,1.8),'line-dasharray':[5,2,1,2]}},
 {id:'overlay-here',type:'background',layout:{visibility:'none'}},
 {...V,id:'t-road',type:'symbol','source-layer':'roads',minzoom:13.5,layout:{'symbol-placement':'line','text-field':['get','name'],'text-font':UI,'text-size':12},paint:{...halo,'text-color':'#7c6a4c'}},
 {...V,id:'t-sea',type:'symbol','source-layer':'water',filter:['all',is('Point'),kind('ocean','sea','bay','lake')],layout:{'text-field':nm,'text-font':['Libre Caslon Text Italic','Libre Caslon Text'],'text-size':['match',['get','kind'],'ocean',21,'sea',15,14],'text-max-width':7},paint:{'text-color':'#2f6a6f','text-halo-color':'#cfe3e0','text-halo-width':1.2}},
 {...V,id:'t-river',type:'symbol','source-layer':'water',minzoom:9,filter:['all',is('LineString'),kind('river')],layout:{'symbol-placement':'line','text-field':['get','name'],'text-font':['Libre Caslon Text Italic','Libre Caslon Text'],'text-size':13},paint:{'text-color':'#2f6a6f','text-halo-color':'#e4eee6','text-halo-width':1.3}},
 {...V,id:'t-ham',type:'symbol','source-layer':'places',minzoom:10.3,filter:['all',kind('locality','neighbourhood'),['in',['coalesce',['get','kind_detail'],''],['literal',['hamlet','isolated_dwelling','locality','']]],['!',['in',['get','name'],['literal',own]]]],layout:{'text-field':['get','name'],'text-font':UI,'text-size':12,'symbol-sort-key':['coalesce',['get','min_zoom'],15],'text-padding':4},paint:{...halo,'text-color':'#75664c'}},
 {...V,id:'t-vil',type:'symbol','source-layer':'places',minzoom:8,filter:['all',kind('locality'),['==',['get','kind_detail'],'village'],['!',['in',['get','name'],['literal',own]]]],layout:{'text-field':['get','name'],'text-font':UI,'text-size':by(8,11.5,12,14),'symbol-sort-key':['coalesce',['get','min_zoom'],14],'text-padding':5},paint:{...halo,'text-color':'#63543b'}},
 {...V,id:'t-town',type:'symbol','source-layer':'places',minzoom:3.4,filter:['all',kind('locality'),['in',['get','kind_detail'],['literal',['city','town']]],['!',['in',['get','name'],['literal',own]]],['<=',['coalesce',['get','min_zoom'],9],['+',['zoom'],1]]],layout:{'text-field':['coalesce',['get','name:en'],['get','name']],'text-font':UI,'text-size':['interpolate',['linear'],['zoom'],4,['+',9,['*',.28,['coalesce',['get','population_rank'],6]]],10,['+',11,['*',.5,['coalesce',['get','population_rank'],6]]]],'symbol-sort-key':['-',['coalesce',['get','min_zoom'],9],['*',.1,['coalesce',['get','population_rank'],0]]],'text-padding':8},paint:halo},
 {...V,id:'t-state',type:'symbol','source-layer':'places',minzoom:4,maxzoom:8.5,filter:kind('region'),layout:{'text-field':nm,'text-font':CAP,'text-size':by(4,11,7,17),'text-letter-spacing':.14,'text-transform':'uppercase','text-max-width':7},paint:{...halo,'text-color':'#8a7452','text-opacity':.9}},
 {...V,id:'t-land',type:'symbol','source-layer':'places',maxzoom:7,filter:kind('country'),layout:{'text-field':nm,'text-font':CAP,'text-size':by(2,12,5,21),'text-max-width':7,'symbol-sort-key':['coalesce',['get','min_zoom'],5]},paint:halo}]})};
})();
