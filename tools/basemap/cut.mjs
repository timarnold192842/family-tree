// Cuts our corner of the world out of a Protomaps build (OpenStreetMap data, ODbL) into static/basemap/*.js
//   cd tools/basemap && npm install && node cut.mjs 20261226
// Run again only when places are added far from the old ones. Needs site/atlas-data.js, so build first.
// Each file is a script holding many tiles, so the map also works from a plain folder with no server.
import fs from 'fs';import zlib from 'zlib';import {PMTiles} from 'pmtiles';import {VectorTile} from '@mapbox/vector-tile';import Pbf from 'pbf';import vt from 'vt-pbf';
const root=new URL('../../',import.meta.url).pathname,out=root+'static/basemap/';
const build=process.argv[2]||'20261226',src=new PMTiles(`https://build.protomaps.com/${build}.pmtiles`);
const t=fs.readFileSync(root+'site/atlas-data.js','utf8'),A=JSON.parse(t.slice(t.indexOf('{'),t.lastIndexOf('}')+1)),PL=Object.values(A.places).map(p=>[p[2],p[1]]);
const TX=(lo,z)=>(lo+180)/360*2**z,TY=(la,z)=>(1-Math.asinh(Math.tan(la*Math.PI/180))/Math.PI)/2*2**z;
// how far around each place to go, in km, at each zoom
const REACH={6:480,7:160,8:80,9:42,10:18,11:8,12:3.2,13:1.3},want=new Set;
for(let z=0;z<4;z++)for(let x=0;x<2**z;x++)for(let y=0;y<2**z;y++)want.add(`${z}/${x}/${y}`);
for(let z=4;z<=5;z++)for(let x=Math.floor(TX(-140,z));x<=Math.floor(TX(50,z));x++)for(let y=Math.floor(TY(73,z));y<=Math.floor(TY(5,z));y++)want.add(`${z}/${x}/${y}`);
for(const[lo,la]of PL)for(const z in REACH){const r=REACH[z]/111,k=Math.cos(la*Math.PI/180);for(let x=Math.floor(TX(lo-r/k,z));x<=Math.floor(TX(lo+r/k,z));x++)for(let y=Math.floor(TY(la+r,z));y<=Math.floor(TY(la-r,z));y++)want.add(`${z}/${x}/${y}`)}
const KEEP={boundaries:['kind','kind_detail','disputed'],earth:['kind'],landcover:['kind'],landuse:['kind'],places:['kind','kind_detail','name','name:en','population_rank','min_zoom','capital'],roads:['kind','kind_detail','name','is_tunnel'],water:['kind','kind_detail','name','name:en','min_zoom'],buildings:['kind']};
// half-pixel coordinates are plenty: fewer digits, and specks can go
const E=1024,area=r=>{let a=0;for(let i=0,j=r.length-1;i<r.length;j=i++)a+=(r[j].x-r[i].x)*(r[j].y+r[i].y);return Math.abs(a/2)};
const thin=(q,t)=>{if(q.length<5)return q;const keep=new Uint8Array(q.length);keep[0]=keep[q.length-1]=1;const far=(0+q.length)>>1,st=q[0].x===q[q.length-1].x&&q[0].y===q[q.length-1].y?(keep[far]=1,[[0,far],[far,q.length-1]]):[[0,q.length-1]];while(st.length){const[a,b]=st.pop();let m=t*t,k=0;const dx=q[b].x-q[a].x,dy=q[b].y-q[a].y,L=dx*dx+dy*dy||1;for(let i=a+1;i<b;i++){const u=Math.max(0,Math.min(1,((q[i].x-q[a].x)*dx+(q[i].y-q[a].y)*dy)/L)),ex=q[i].x-q[a].x-u*dx,ey=q[i].y-q[a].y-u*dy,d=ex*ex+ey*ey;if(d>m){m=d;k=i}}if(k){keep[k]=1;st.push([a,k],[k,b])}}return q.filter((_,i)=>keep[i])};
const round=(g,ext,type,min,tol)=>{const o=[];for(const r of g){const q=[];for(const p of r){const x=Math.round(p.x*E/ext),y=Math.round(p.y*E/ext),l=q[q.length-1];if(!l||type===1||l.x!==x||l.y!==y){const m=q[q.length-2];if(type!==1&&m&&(l.x-m.x)*(y-m.y)===(l.y-m.y)*(x-m.x)&&(l.x-m.x)*(x-l.x)+(l.y-m.y)*(y-l.y)>0)q.pop();q.push({x,y})}}
  const f=type===1?q.filter(p=>p.x>=0&&p.x<E&&p.y>=0&&p.y<E):thin(q,tol).slice();q.length=0;q.push(...f);if(type===1&&q.length||type===2&&q.length>1||type===3&&q.length>3&&area(q)>=min)o.push(q);else if(type===3&&!o.length)return[]}return o};
const LU=new Set(['forest','wood','park','cemetery','wetland','beach','sand','residential','industrial','orchard','farmyard','glacier']);
const slim=(buf,z)=>{const T=new VectorTile(new Pbf(buf)),L={};
  for(const n in KEEP){const l=T.layers[n];if(!l||n==='buildings'&&z<13)continue;const fs_=[];for(let i=0;i<l.length;i++){const f=l.feature(i),p=f.properties,q={};
      if(n==='landuse'&&(!LU.has(p.kind)||z<6||z<11&&!/^(forest|wood|residential|glacier)$/.test(p.kind)))continue;if(n==='roads'&&(p.kind==='path'||p.kind==='ferry'||p.kind==='other'&&z<13||p.kind==='minor_road'&&z<12||p.kind==='major_road'&&z<8||p.kind==='rail'&&z<9))continue;if(n==='places'&&p.kind==='neighbourhood'&&z<11)continue;
      for(const k of KEEP[n])if(p[k]!==undefined&&!(k==='name:en'&&p[k]===p.name)&&!(k==='name'&&n==='roads'&&z<12))q[k]=p[k];
      const g=round(f.loadGeometry(),l.extent,f.type,n==='landuse'||n==='landcover'?z<11?160:z<13?60:16:n==='water'?z<7?1:8:4,n==='landuse'||n==='landcover'?z<11?2.2:1.5:n==='boundaries'||n==='roads'?1:z<7?0:.8);if(!g.length)continue;fs_.push({id:undefined,type:f.type,properties:q,extent:E,loadGeometry:()=>g})}
    if(fs_.length)L[n]={version:2,name:n,extent:E,length:fs_.length,feature:i=>fs_[i]}}
  return Object.keys(L).length?zlib.gzipSync(Buffer.from(vt.fromVectorTileJs({layers:L})),{level:9}):null};
const list=[...want];console.log(build,'tiles wanted',list.length);const groups={},by={};let done=0,i=0;
const key=(z,x,y)=>z<6?'world':z<10?`${x>>(z-6)}-${y>>(z-6)}`:`d${x>>(z-8)}-${y>>(z-8)}`; // same rule as tileFile() in src/basemap.js
await Promise.all(Array.from({length:24},async()=>{while(i<list.length){const id=list[i++],[z,x,y]=id.split('/').map(Number);let r;for(let n=0;;n++)try{const c=process.env.CACHE&&`${process.env.CACHE}/${z}-${x}-${y}`;if(c&&fs.existsSync(c)){r={data:fs.readFileSync(c)}}else{r=await src.getZxy(z,x,y);if(c&&r)fs.writeFileSync(c,new Uint8Array(r.data))}break}catch(e){if(n>5)throw e;await new Promise(q=>setTimeout(q,600*2**n))}
  const b=r&&slim(new Uint8Array(r.data),z);if(b){(groups[key(z,x,y)]??={})[id]=b.toString('base64');by[z]=(by[z]||0)+b.length}if(++done%1000===0)console.log(done)}}));
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
for(const g in groups)fs.writeFileSync(out+g+'.js',`BASEMAP(${JSON.stringify(g)},${JSON.stringify(groups[g])})`);
fs.writeFileSync(out+'index.js',`window.BASEMAP_FILES=${JSON.stringify(Object.keys(groups))};window.BASEMAP_BUILD="${build}";`);
console.log('files',Object.keys(groups).length,'KB by zoom',Object.fromEntries(Object.entries(by).map(([z,b])=>[z,Math.round(b/1024)])));
