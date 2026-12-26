// Interactive maps. Needs leaflet.js and atlas-data.js. Works from a web page and from a plain folder.
(()=>{
const A=window.ATLAS,F=window.FAMILY;if(!window.L||!A||!F)return;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,touch=matchMedia('(pointer:coarse)').matches,local=location.protocol==='file:';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const BR=[['a','Arnold','#d4552a'],['c','Undeutsch','#a39312'],['k','Annestrand','#2f74c0'],['l','Lee','#12806a'],['h','Hillman','#c2367f'],['w','Werstler','#6d4bbd']];const FID={a:'arnold',c:'undeutsch',k:'annestrand',l:'lee',h:'hillman',w:'werstler'},off=b=>!!window.Tree?.hid(FID[b]);
const COL=Object.fromEntries(BR.map(b=>[b[0],b[2]]));
const branch=k=>{const s=/^[a-z]/.test(k)?k[0]:'';let n=+String(k).replace(/^[a-z]/,'');while(n>3)n>>=1;return s==='h'?(n===3?'w':'h'):s==='k'?(n===3?'l':'k'):n===3?'c':'a'};
const names=Object.fromEntries([...F.P,...F.KP,...(F.HP||[])].map(p=>[String(p[0]),p[2]]));
const LB=[['United States',39.5,-98,2,5.4,'c'],['Canada',55,-100,2,5,'c'],['Germany',51.4,9.6,3.6,6.6,'c'],['England',52.6,-1.2,4,7,'c'],['Cornwall',50.42,-4.75,6.8,9,'c'],['Sweden',62.5,15.5,3.6,6.4,'c'],['Poland',52.3,19.4,4,7,'c'],['Austria',47.45,14.4,5,7.4,'c'],['Ukraine',49.2,30.5,4,7,'c'],['France',47,2.6,4,6.4,'c'],['Ireland',53.2,-7.9,4.6,7,'c'],
['Atlantic Ocean',44,-38,2,5.2,'s'],['North Sea',56,3.4,4.6,7,'s'],['Lake Huron',44.9,-82.4,5.8,9,'s'],['Lake Michigan',43.6,-87.1,5.8,9,'s'],['Baltic Sea',55.6,16.5,5,8,'s'],['Saginaw Bay',43.86,-83.55,8,10.4,'s'],
['Michigan',44.35,-84.9,5,8.4,'r'],['Ohio',40.3,-82.7,5,8,'r'],['Ontario',44,-80.6,5.4,8.4,'r'],['Oregon',43.9,-120.6,4.4,7,'r'],['Bavaria',48.75,11.6,5.6,8.2,'r'],['Saxony',51.05,13.3,6.2,8.6,'r'],['Thuringia',50.86,11.05,6.2,8.4,'r'],['Pomerania',53.95,16.1,5.6,8.6,'r'],['Hesse',50.6,9.1,6,8.6,'r'],['West Prussia',53.35,18.5,6,8.6,'r'],['Dalarna',60.9,14.7,5.6,9,'r'],['Georgia',32.9,-83.5,4.8,8.6,'r'],['Alabama',33.1,-86.9,5,8.6,'r'],['Georgia',34.42,-84.2,8.7,10.6,'r'],['Alabama',34.3,-86,8.7,10.6,'r'],['Tennessee',35.75,-86.5,5,8.6,'r'],['Texas',31.4,-99.2,4.4,8,'r'],['Virginia',37.5,-78.6,5,8,'r'],['South Carolina',34.35,-81.3,5.4,8.6,'r'],['North Carolina',35.35,-80.7,5.4,8.6,'r'],
['Atlanta',33.749,-84.388,5.4,10,'t'],['Chattanooga',35.046,-85.309,7,10.4,'t'],['San Antonio',29.424,-98.494,5.4,8.6,'t'],['Örebro',59.275,15.213,6.6,10,'t'],
['Chicago',41.88,-87.63,5.6,9,'t'],['Detroit',42.33,-83.05,6,9,'t'],['Toronto',43.65,-79.38,6,9,'t'],['London',51.51,-.13,5,9,'t'],['Paris',48.86,2.35,5,8,'t'],['Vienna',48.21,16.37,5.6,9,'t'],['Prague',50.08,14.43,5.6,9,'t'],['Munich',48.14,11.58,5.8,9,'t'],['Nuremberg',49.45,11.08,7,9.6,'t'],['Leipzig',51.34,12.37,7,9.6,'t'],['Dresden',51.05,13.74,7,9.6,'t'],['Gdańsk',54.35,18.65,6,9,'t'],['Warsaw',52.23,21.01,5.6,9,'t'],['Copenhagen',55.68,12.57,5.4,8,'t'],['Boston',42.36,-71.06,5.4,8,'t'],['Truro',50.263,-5.051,8,10.2,'t']];
const icon=(html,cls,s=0)=>L.divIcon({html,className:cls,iconSize:[s,s],iconAnchor:[s/2,s/2]});
const EX='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3h5v5M17 3l-6 6M8 17H3v-5M3 17l6-6"/></svg>';
// ---- a base map: tinted relief far out, detailed sheets close in
function base(box,o={}){
  box.classList.add('mbox','full0');if(touch)box.classList.add('touch');else box.classList.add('mouse');
  const el=document.createElement('div');box.prepend(el);
  const m=L.map(el,{zoomControl:false,attributionControl:false,zoomSnap:.25,zoomDelta:1,wheelPxPerZoomLevel:90,scrollWheelZoom:true,dragging:true,touchZoom:true,doubleClickZoom:true,minZoom:1,maxZoom:18,maxBounds:[[8,-136],[75,60]],maxBoundsViscosity:.9,zoomAnimation:!calm&&!o.flat,fadeAnimation:!calm,renderer:L.svg({padding:.5})}).setView([50,-20],4,{animate:false});
  const pane=(n,z)=>{const p=m.createPane(n);p.style.zIndex=z;p.style.pointerEvents='none';return p};pane('live',150);pane('sheets',200);pane('old',250);pane('lab',420);
  if(local&&navigator.onLine)L.tileLayer('https://sgx.geodatenzentrum.de/wmts_topplus_open/tile/1.0.0/web/default/WEBMERCATOR/{z}/{y}/{x}.png',{pane:'live',minZoom:8,maxZoom:18,className:'tl'}).on('tileload',()=>m.live=true).addTo(m);
  const sh=A.sheets.filter(s=>!(o.skip||[]).includes(s[0])).map((s,i)=>({n:s[0],b:L.latLngBounds([s[1],s[2]],[s[3],s[4]]),u:s[5],i,l:null}));
  const labs=LB.map(l=>({l,m:L.marker([l[1],l[2]],{pane:'lab',interactive:false,keyboard:false,icon:icon(`<span class="${l[5]}">${l[0]}</span>`,'lb')})}));
  const res=z=>156543.034/2**z,dp=Math.max(1.5,Math.min(1.7,devicePixelRatio||1));let flying=false;
  const draw=()=>{const z=m.getZoom(),v=m.getBounds().pad(.15),r=res(z);
    for(const s of sh){const want=s.i===0||(r<s.u*3.2*dp&&v.intersects(s.b));
      if(want&&!s.l)s.l=L.imageOverlay('sheets/'+s.n+'.webp',s.b,{pane:'sheets',zIndex:s.i+1,className:'sheet',alt:''}).addTo(m);
      else if(!want&&s.l&&r>s.u*5*dp){s.l.remove();s.l=null}}
    if(!o.nolab)for(const t of labs){const on=z>=t.l[3]&&z<=t.l[4]&&v.contains([t.l[1],t.l[2]]);if(on!==m.hasLayer(t.m))on?t.m.addTo(m):t.m.remove()}
    const c=m.getCenter();let u=1e9;for(const s of sh)if(s.b.contains(c)&&s.u<u)u=s.u;
    m.sharp=m.live?18:Math.min(18,Math.max(4,Math.log2(156543.034/(u/2.7))));
    if(!flying&&z>m.sharp+.3)m.setZoom(m.sharp);
    if(zi)zi.disabled=!m.live&&z>=m.sharp-.1};
  m.fly=(b,opt={})=>{flying=true;const f=()=>{flying=false;m.off('moveend',f);draw()};const p={maxZoom:opt.max||16,paddingTopLeft:opt.tl||[30,30],paddingBottomRight:opt.br||[30,30],duration:1.6};b=L.latLngBounds(b);if(calm||opt.now||!m._loaded)m.fitBounds(b,{...p,animate:false});else m.flyToBounds(b,p);m.on('moveend',f);if(calm||opt.now)f()};
  const c=document.createElement('div');c.className='mctl';c.innerHTML=`<button type="button" aria-label="Full screen">${EX}</button><button type="button" aria-label="Zoom in">+</button><button type="button" aria-label="Zoom out">−</button>`;box.append(c);
  const[fs,zi,zo]=c.children;zi.onclick=()=>m.setZoom(Math.min(m.getZoom()+1,m.sharp||18));zo.onclick=()=>m.zoomOut(1);
  const at=document.createElement('div');at.className='matt';at.textContent=o.att||'Relief: GEBCO. Maps: © BKG, USGS';box.append(at);
  if(0){const t=document.createElement('div');t.className='mtip';t.textContent='Tap to explore';box.append(t)}
  const full=on=>{box.classList.toggle('full',on);document.documentElement.style.overflow=on?'hidden':'';fs.innerHTML=on?'×':EX;fs.setAttribute('aria-label',on?'Close full screen':'Full screen');
    if(touch)for(const h of['dragging','touchZoom','doubleClickZoom'])m[h][on?'enable':'disable']();if(on)m.scrollWheelZoom.enable();else m.scrollWheelZoom.disable();setTimeout(()=>{m.invalidateSize({pan:false});box.dispatchEvent(new Event('resized'))},60)};
  m.full=full;fs.onclick=()=>full(!box.classList.contains('full'));addEventListener('keydown',e=>{if(e.key==='Escape'&&box.classList.contains('full'))full(false)});
  fs.remove();
  m.on('moveend zoomend',draw);m.redrawBase=draw;new ResizeObserver(()=>m.invalidateSize({pan:false})).observe(box);return m}
// labels that would run into each other step aside: try right, left, then hide
const tidy=(m,sel)=>requestAnimationFrame(()=>{const B=m.getContainer(),W=B.getBoundingClientRect(),got=[],hit=(a,b)=>a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top;
  B.parentNode.querySelectorAll('.mctl button,.mtip').forEach(e=>got.push(e.getBoundingClientRect()));
  B.querySelectorAll('.stop,.pt svg').forEach(e=>{const q=e.getBoundingClientRect();got.push({left:q.left+3,right:q.right-3,top:q.top+3,bottom:q.bottom-3,o:e})});
  B.querySelectorAll(sel).forEach(e=>{const own=e.parentNode.matches('.stop')?e.parentNode:e.previousElementSibling;e.style.visibility='';e.classList.remove('left');const ok=()=>{const q=e.getBoundingClientRect();return q.left>W.left-1&&q.right<W.right+1&&!got.some(g=>g.o!==own&&hit(q,g))?q:null};
    let q=ok();if(!q&&sel==='.stop i'){e.classList.add('left');q=ok()}if(q)got.push(q);else e.style.visibility='hidden'});
  const p=m.getPane('lab');p&&p.querySelectorAll('span').forEach(e=>{const q=e.getBoundingClientRect();e.style.opacity=got.some(g=>hit(q,g))?0:''})});
const later=(el,f)=>{const io=new IntersectionObserver(e=>{if(e.some(x=>x.isIntersecting)){io.disconnect();f()}},{rootMargin:'500px'});io.observe(el)};
// ---- the farms, then and now
const fb=document.getElementById('farmbox');let farmed=0;const farm=()=>{document.getElementById('farm').hidden=false;if(farmed)return;farmed=1;
  const m=base(fb,{flat:1,nolab:1,skip:['farm-air'],notip:1,att:'1896 atlas; USGS'}),pr=A.parcels;
  const fa=A.sheets.find(s=>s[0]==='farm-air'),air=L.imageOverlay('sheets/farm-air.webp',[[fa[1],fa[2]],[fa[3],fa[4]]],{pane:'sheets',zIndex:99}).addTo(m);
  L.imageOverlay('maps/farm-1896.jpg',[[A.old[0],A.old[1]],[A.old[2],A.old[3]]],{pane:'old'}).addTo(m);
  const mid=k=>L.latLngBounds(pr[k]).getCenter();[['g','John G. Arnold','#ff4a36'],['m40','John Michael','#ff4a36'],['m30','John Michael','#ff4a36'],['k','Thomas Kolb','#38b6ea']].forEach(([k,n,c])=>{L.polygon(pr[k],{color:c,weight:4,fillColor:c,fillOpacity:.07,interactive:false}).addTo(m);L.marker(mid(k),{icon:icon(`<span>${n}</span>`,'parcel'),interactive:false,keyboard:false}).addTo(m)});
  m.fly([].concat(...Object.values(pr)),{now:1,max:17,tl:[14,14],br:[14,14]});
  const sw=document.createElement('button');sw.id='swipe';sw.type='button';sw.setAttribute('aria-label','Slide between 1896 and today');fb.append(sw);
  fb.insertAdjacentHTML('beforeend','<span class="side" style="left:12px">1896</span><span class="side" style="right:12px;bottom:30px">Today</span>');
  let v=.5;const old=m.getPane('old'),cut=()=>{const w=fb.clientWidth,o=m.containerPointToLayerPoint([0,0]);sw.style.left=v*100+'%';old.style.clipPath='none';old.style.clip=`rect(${o.y-50}px,${o.x+w*v}px,${o.y+fb.clientHeight+50}px,${o.x-9999}px)`};
  const set=x=>{v=Math.max(.02,Math.min(.98,x));cut()};m.on('move zoom moveend zoomend resize viewreset',cut);cut();
  let dg=false;sw.addEventListener('pointerdown',e=>{dg=true;sw.setPointerCapture(e.pointerId);e.stopPropagation()});sw.addEventListener('pointermove',e=>{if(dg){const q=fb.getBoundingClientRect();set((e.clientX-q.left)/q.width)}});['pointerup','pointercancel'].forEach(k=>sw.addEventListener(k,()=>dg=false));
  sw.addEventListener('keydown',e=>{const d={ArrowLeft:-.05,ArrowRight:.05}[e.key];if(d){e.preventDefault();set(v+d)}});
  document.getElementById('fb').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const on=b.dataset.b==='air';on?air.addTo(m):air.remove();document.querySelectorAll('#fb button').forEach(x=>x.setAttribute('aria-pressed',x===b))});
};
// ---- the family atlas: everyone, everywhere, through time
const box=document.getElementById('amap');if(!box)return;
const $=i=>document.getElementById(i),say=$('say'),R=$('yin'),Y0=1510,Y1=2020;let year=1853,m,mk=[],jl=[],life=null,playing=0,last=0,ready=[];
const where=(k,y)=>{const[b,d,,ev]=A.lives[k];if(y<b||y>d)return null;let p=ev[0][1];for(const e of ev)if(e[0]<=y&&e[2]!=='buried')p=e[1];return p};
const tell=(t,x)=>say.innerHTML=t?`<h3>${esc(t)}</h3><p>${esc(x)}</p>`:'';
const pie=(c,n)=>{const r=Math.min(30,13+5.2*Math.sqrt(n)),s=2*r+6,q=s/2;let a=-Math.PI/2,h='';const ks=Object.keys(c);
  if(ks.length===1)h=`<circle cx="${q}" cy="${q}" r="${r}" fill="${COL[ks[0]]}"/>`;else for(const k of ks){const b=a+c[k]/n*2*Math.PI;h+=`<path fill="${COL[k]}" d="M${q} ${q}L${q+r*Math.cos(a)} ${q+r*Math.sin(a)}A${r} ${r} 0 ${b-a>Math.PI?1:0} 1 ${q+r*Math.cos(b)} ${q+r*Math.sin(b)}Z"/>`;a=b}
  return[`<svg width="${s}" height="${s}">${h}<circle cx="${q}" cy="${q}" r="${r}" fill="none" stroke="#fff" stroke-width="3"/><circle cx="${q}" cy="${q}" r="${Math.max(8,r*.5)}" fill="#fff"/><text x="${q}" y="${q+4.6}" text-anchor="middle" font-family="Figtree,system-ui,sans-serif" font-weight="800" font-size="13" fill="#1c2b22">${n}</text></svg>`,s]};
const dots=()=>{mk.forEach(x=>x.remove());mk=[];if(life)return;const at={};for(const k in A.lives){if(off(branch(k)))continue;const p=where(k,Math.floor(year));if(p)(at[p]=at[p]||[]).push(k)}
  const g=[];Object.keys(at).sort((a,b)=>at[b].length-at[a].length).forEach(p=>{const q=A.places[p],pt=m.latLngToLayerPoint([q[1],q[2]]),h=g.find(h=>h.pt.distanceTo(pt)<46);if(h){h.ps.push(p);h.k.push(...at[p])}else g.push({pt,ps:[p],k:[...at[p]],q})});
  for(const h of g){const c={};h.k.forEach(k=>{const b=branch(k);c[b]=(c[b]||0)+1});const[s,w]=pie(c,h.k.length),nm=h.ps.length>1&&span(h.ps)>.35?area(h.ps):h.q[0].split(',')[0]+(h.ps.length>1?' area':'');
    const x=L.marker([h.q[1],h.q[2]],{icon:icon(`${s}<b>${esc(nm)}</b>`,'pt',w),title:'',alt:`${nm}: ${h.k.length} people`,riseOnHover:true}).addTo(m);
    x.on('click',()=>{if(h.ps.length>1&&m.getZoom()<11.5&&span(h.ps)>.004)m.fly(h.ps.map(p=>[A.places[p][1],A.places[p][2]]),{max:13,tl:[70,70],br:[70,150]});else pop(h)});mk.push(x)}tidy(m,'.pt b')};
// a group of places is named for the smallest area that holds them all
const area=ps=>{const S=f=>{const s=new Set(ps.map(f));return s.size===1?[...s][0]:''},q=p=>A.places[p],near=p=>{const[n,la,lo]=q(p);if(lo<-30)return/Georgia/.test(n)?'Georgia':/D\.C\./.test(n)?n:n.split(', ').pop();if(lo<0)return la<50.7&&lo<-4.3?'Cornwall':'England';
  if(la>57)return'Sweden';if(lo>16&&la<49)return'Austria';if(/Pomerania/.test(n))return'Pomerania';if(/West Prussia/.test(n))return'West Prussia';if(/Bavaria/.test(n))return'Bavaria';if(lo<9.2&&la<50.6)return'Around Frankfurt';if(la>52.2&&la<52.7&&lo>13)return'Berlin';if(/Saxony|Thuringia|Erfurt|Gotha|Leuna/.test(n))return'Thuringia and Saxony';if(la>53&&lo<10.3)return'Hamburg';return'Germany'};
  const wide=p=>{const[,la,lo]=q(p);return lo<-30?(near(p)==='Ontario'?'Canada':'United States'):lo<0?'England':la>57?'Sweden':lo>16&&la<49?'Austria':lo>16.2?'Pomerania and Prussia':'Germany'};
  return S(near)||(ps.every(p=>q(p)[2]<-75&&q(p)[2]>-92&&q(p)[1]<37)?'Georgia and nearby states':'')||S(wide)||S(p=>{const lo=q(p)[2];return lo<-30?'North America':q(p)[1]>57?'Sweden':'Europe'})};
const span=ps=>{const b=L.latLngBounds(ps.map(p=>[A.places[p][1],A.places[p][2]]));return Math.max(b.getNorth()-b.getSouth(),b.getEast()-b.getWest())};
let pp;const unpop=()=>{pp?.remove();pp=null};
const pop=h=>{unpop();const y=Math.floor(year);pp=document.createElement('div');pp.className='pop';pp.innerHTML=`<button type="button" class="x" aria-label="Close">×</button><h4>${esc(h.ps.length>1?(span(h.ps)>.35?area(h.ps):h.q[0].split(',')[0]+' area'):h.q[0])}</h4><p>${h.q[3]?esc(h.q[3])+' ':''}Family living here in ${y}:</p><ul>${h.k.sort((a,b)=>A.lives[a][0]-A.lives[b][0]).map(k=>`<li><button type="button" data-k="${k}"><i style="background:${COL[branch(k)]}"></i><div>${esc(names[k])}<span>${y-A.lives[k][0]<1?'newborn':'about '+(y-A.lives[k][0])+' years old'}</span></div></button></li>`).join('')}</ul>`;
  pp.onclick=e=>{const b=e.target.closest('[data-k]');if(b){window.openPerson?.(b.dataset.k)}else if(e.target.closest('.x'))unpop()};box.append(pp);pp.querySelector('.x').focus({preventScroll:true})};
// journeys bend gently over the sea
const route=v=>{const out=[];const pr=L.CRS.EPSG3857;for(let i=1;i<v.length;i++){const a=pr.project(L.latLng(A.places[v[i-1]].slice(1,3))),b=pr.project(L.latLng(A.places[v[i]].slice(1,3))),d=a.distanceTo(b),cx=(a.x+b.x)/2-(b.y-a.y)*.12,cy=(a.y+b.y)/2+Math.abs(b.x-a.x)*(d>2e6?.16:.08);for(let t=i>1?1:0;t<=40;t++){const s=t/40,w=1-s;out.push(pr.unproject(L.point(w*w*a.x+2*w*s*cx+s*s*b.x,w*w*a.y+2*w*s*cy+s*s*b.y)))}}return out};
const paths=()=>{for(const j of jl){const f=(year-j.y[0])/(j.y[1]-j.y[0]);if(f<=0||life||m.getZoom()>8.5||off(branch(j.p[0]))){j.l.remove();j.h.remove();j.d.remove();continue}
  const e=Math.min(1,f),n=Math.max(2,Math.round(e*j.r.length)),fresh=year<j.y[1]+4;j.l.setLatLngs(j.r.slice(0,n));j.h.setLatLngs(j.r.slice(0,n));
  j.l.setStyle({opacity:fresh?1:.5,weight:fresh?4:2.2});j.h.setStyle({opacity:fresh?.9:0});if(!m.hasLayer(j.h))j.h.addTo(m);if(!m.hasLayer(j.l))j.l.addTo(m);
  if(f<1){j.d.setLatLng(j.r[n-1]);if(!m.hasLayer(j.d))j.d.addTo(m)}else j.d.remove()}};
let told='';const setY=(y,o={})=>{const was=Math.floor(year);year=Math.max(Y0,Math.min(Y1,y));$('yr').textContent=Math.floor(year);R.value=year;R.setAttribute('aria-valuetext','Year '+Math.floor(year));if(!m)return;if(Math.floor(year)!==was||o.force){dots();unpop()}paths();
  if(!o.quiet){const j=A.journeys.filter(j=>!off(branch(j.p[0]))&&year>=j.y[0]&&year<j.y[1]+(playing?5:1)).pop();if(j){if(told!==j.id){told=j.id;tell((j.l||j.y[0])+': '+j.t,j.x)}}else if(told){told='';tell()}}};
const stop=()=>{playing=0;$('play').textContent='Play'};
const tick=t=>{if(!playing)return;const dt=Math.min(.1,(t-last)/1000);last=t;const busy=A.journeys.some(j=>year>=j.y[0]-.5&&year<j.y[1]+.6);setY(year+dt*(busy?1.1:year<1780?26:9));if(year>=Y1)return stop();requestAnimationFrame(tick)};
const unlife=()=>{if(life){life.forEach(l=>l.remove());life=null}};
const T=[['All of it',[[26,-124],[62,22]],1853,'The whole family, 1510 to 2020','Press play and watch five centuries go by. Each circle is a place, and the number is how many of our ancestors were living there.'],
['The mill valley',[[50.566,11.95],[50.608,12.05]],1688,'The mill valley','The Undeutsch family ran watermills along the little Weida river for more than two centuries.'],
['Bavarian villages',[[49.02,10.45],[49.4,10.95]],1828,'Bavarian villages','The Arnolds, Riegels and Kolbs lived within about 25 miles of each other before anyone thought of Michigan.'],
['Cornwall',[[50.1,-5.75],[50.48,-4.6]],1790,'Cornwall','The Griggs and Coads farmed around St Dennis. Many of their baptisms and weddings survive in the parish registers.'],
['Pomerania and Prussia',[[52.9,12.9],[54.3,19.6]],1800,'Pomerania and West Prussia','The Draves, Pommerening, Arndt and Zoellman families came from villages here. Most of this land is now in Poland.'],
['Berlin and Thuringia',[[50.75,10.4],[52.6,13.7]],1880,'Berlin and Thuringia','A miller\'s son became a Berlin tailor. His son was a butcher, and his grandson a locksmith in Erfurt.'],
['Frankfurt',[[49.6,8.45],[50.35,8.9]],1905,'Frankfurt','Jossy\'s family lived around Bornheim, which was once a village just outside the city.'],
['Crossing the ocean',[[34,-90],[59,22]],1853.6,'Crossing the ocean','Harburg to New York took John G. Arnold nine weeks under sail. Seventy years later, Wilhelm Undeutsch crossed by steamship.'],
['Bay City',[[43.52,-83.99],[43.65,-83.76]],1896,'Bay City, Michigan','By 1896 the Arnolds, Kolbs, Griggs and Kleinerts all had farms within about ten miles of each other.'],
['Hamilton, Ohio',[[39.36,-84.62],[39.44,-84.5]],1930,'Hamilton, Ohio','Wilhelm and Susanna married here in 1924. William was born the next year.'],
['Sweden to Oregon',[[36,-126],[66,24]],1967.5,'Sweden to Oregon','Stig and Britta Annestrand flew the family west in 1967. He came to work on high-voltage power lines.'],
['Georgia and Tennessee',[[33.9,-85.75],[35.25,-84.45]],1967,'The Lees of Georgia and Tennessee','From a widow\'s farm near Aragon in 1920 to a rented farm at Pine Log, and then up Lookout Mountain, where Bob Lee grew up. By 1967 his parents were in Chattanooga, just over the state line.'],
['Sweden',[[58.55,13.5],[60.5,16.6]],1930,'Kelly\'s Swedish families','Stig\'s people farmed around Hedemora and Husby, in Dalarna. Britta\'s lived near Gullspång, about 115 miles to the southwest.'],
['The Carolinas to Georgia',[[33.2,-85.6],[36.1,-78.9]],1862,'The Carolinas to Georgia','Several families on Kelly\'s Lee side came to Georgia from the Carolinas. The Poseys were from North Carolina. John Lee and George Yarbrough were from South Carolina. By 1877 they were all in the same few counties.'],
['Berlin to Texas',[[16,-104],[56,16]],1985.5,'Bob and Barbara Lee','From Lookout Mountain to Berlin and Wiesbaden, then Washington, D.C., and Texas. Bob also served in Vietnam, which is off the edge of this map.']];
// a dot in the family's colour
const TC={13:'l',11:'l',14:'l',12:'k',10:'k',2:'a',3:'a',1:'c',5:'c',9:'c',6:'c'};
$('tours').innerHTML='<button type="button" id="pfam">Families</button>'+[0,13,11,14,12,10,7,8,9,2,3,4,1,5,6].map(i=>`<button type="button" data-i="${i}" aria-pressed="${!i}">${TC[i]?`<i style="display:inline-block;width:9px;height:9px;border-radius:9px;margin-right:7px;background:${COL[TC[i]]}"></i>`:''}${T[i][0]}</button>`).join('')+'<button type="button" id="farmgo">The farms, 1896 and today</button>';$('farmgo').onclick=e=>{e.stopPropagation();farm()};
const press=i=>$('tours').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.i===String(i)));
const pad=()=>innerWidth<821?{tl:[40,130],br:[56,250]}:{tl:[60,150],br:[90,150]};
const tour=(i,now)=>{const t=T[i];stop();unlife();unpop();press(i);told='';setY(t[2],{quiet:1,force:1});tell(t[3],t[4]);m.fly(innerWidth<700&&i===0?[[33,-86],[57,16]]:t[1],{now,max:14,...pad()})};
const up=f=>m?f():ready.push(f);
let begun=0;const begin=()=>{if(begun)return m.invalidateSize({pan:false});begun=1;m=base(box,{skip:['farm-air'],notip:1});
  jl=A.journeys.map(j=>{const r=route(j.via),c=COL[branch(j.p[0])];return{...j,r,h:L.polyline([],{color:'#fff',weight:8,opacity:.9,interactive:false,lineCap:'round'}),l:L.polyline([],{color:c,weight:4,interactive:false,lineCap:'round'}),d:L.marker(r[0],{icon:icon('','boat',16),interactive:false,keyboard:false,zIndexOffset:500})}});
  m.on('zoomend resize',()=>{dots();paths()});m.on('moveend',()=>tidy(m,life?'.stop i':'.pt b'));m.on('click',()=>unpop());tour(0,1);ready.forEach(f=>f());ready.length=0};
$('tours').onclick=e=>{const b=e.target.closest('[data-i]');if(b){up(()=>tour(+b.dataset.i));b.scrollIntoView({block:'nearest',inline:'center',behavior:calm?'auto':'smooth'})}};
R.min=Y0;R.max=Y1;R.step=1;R.oninput=()=>up(()=>{stop();unlife();setY(+R.value,{force:1})});
$('play').onclick=()=>up(()=>{if(playing)return stop();unlife();if(year>=Y1-1)setY(Y0);if(year===T[0][2])setY(Y0,{force:1});tell();told='';playing=1;last=performance.now();$('play').textContent='Pause';requestAnimationFrame(tick)});
// how many ancestors were alive, by branch
const chart=()=>{const W=510,H=46,N=[];for(let y=Y0;y<=Y1;y+=2){const c={a:0,c:0,k:0,l:0};for(const k in A.lives)if(!off(branch(k))&&y>=A.lives[k][0]&&y<=A.lives[k][1])c[branch(k)]++;N.push(c)}
const mx=Math.max(1,...N.map(c=>Object.values(c).reduce((a,b)=>a+b)));const b0=N.map(()=>0);let h='';for(const[k,,c]of BR){const up=N.map((n,i)=>[i*2,H-(b0[i]+n[k])/mx*(H-3)]),dn=N.map((n,i)=>[i*2,H-b0[i]/mx*(H-3)]).reverse();N.forEach((n,i)=>b0[i]+=n[k]);h+=`<path fill="${c}" d="M${up.concat(dn).map(p=>p[0]+' '+p[1].toFixed(1)).join('L')}Z"/>`}
$('tlg').setAttribute('viewBox',`0 0 ${W} ${H}`);$('tlg').innerHTML=h};chart();
setY(1853);
// follow one person through their life
window.hasLife=k=>{const l=A.lives[k];return l?new Set(l[3].map(e=>e[1])).size:0};
const followLife=k=>{up(()=>{stop();unlife();unpop();press(-1);const l=A.lives[k],ev=l[3],st=[];ev.forEach(e=>{const s=st[st.length-1];if(s&&s.p===e[1])s.t.push(e);else st.push({p:e[1],t:[e]})});life=[];const seen={};
  if(st.length>1){const r=route(st.map(s=>s.p));life.push(L.polyline(r,{color:'#fff',weight:8,opacity:.9,interactive:false}).addTo(m),L.polyline(r,{color:COL[branch(k)],weight:4,interactive:false}).addTo(m))}
  st.forEach((s,i)=>{const q=A.places[s.p];if(seen[s.p])return;seen[s.p]=1;life.push(L.marker([q[1],q[2]],{icon:icon(`${i+1}<i>${esc(q[0].split(',')[0])}, ${s.t[0][0]}</i>`,'stop',30),keyboard:false}).addTo(m))});
  told='';setY(ev[0][0],{quiet:1,force:1});paths();tell(names[k],st.map(s=>`${s.t[0][2][0].toUpperCase()+s.t[0][2].slice(1)} in ${A.places[s.p][0].split(',')[0]}, ${s.t[0][0]}`).join('. ')+'.');m.fly(st.map(s=>A.places[s.p].slice(1,3)),{max:11,...(innerWidth<821?{tl:[50,140],br:[80,260]}:{tl:[80,160],br:[170,290]})})})};
// jump to one place and show who was there
const goPlace=id=>up(()=>{stop();unlife();unpop();press(-1);const q=A.places[id],ys=[];for(const k in A.lives)for(const e of A.lives[k][3])if(e[1]===id)ys.push(e[0]);ys.sort((a,b)=>a-b);const y=ys.length?ys[Math.floor(ys.length/2)]:year;setY(y,{quiet:1,force:1});tell(q[0],(q[3]?q[3]+' ':'')+(ys.length?`We have ${ys.length} dated event${ys.length>1?'s':''} here, ${ys[0]===ys[ys.length-1]?'in '+ys[0]:'from '+ys[0]+' to '+ys[ys.length-1]}.`:''));const w=/only the state/.test(q[3])?1.6:/only the county/.test(q[3])?.25:.012;m.fly([[q[1]-w,q[2]-w*1.6],[q[1]+w,q[2]+w*1.6]],{max:13,...pad()})});
window.Places={open:begin,go:goPlace,follow:followLife,refresh:()=>{chart();if(m){told='';if(!life)tell();unpop();dots();paths()}},tour:i=>i==='farm'||i===99?farm():up(()=>tour(i)),farm};
if(document.body.dataset.v==='places')begin();
})();
