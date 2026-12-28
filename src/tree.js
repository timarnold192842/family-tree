// The family circle: one canvas you can drag, pinch and zoom. Rings are generations, colours are branches.
(()=>{
const F=window.FAMILY,C=window.CONTENT,cv=document.getElementById('ring'),X=cv.getContext('2d'),tip=document.getElementById('tip');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
// one circle for every side: Tim's ancestors keep their numbers, Kelly's start with k, and Elizabeth's with h (she is h1).
// Tim, Kelly, Elizabeth, Simon (s1) and Ruth (r1) are the core: number 1 of their own side. KD says who the children's parents are
const by=Object.fromEntries([...F.P,...F.KP,...(F.HP||[]),...(F.CP||[])].map(p=>[String(p[0]),p])),key=(s,n)=>s+n,num=k=>+String(k).replace(/^[a-z]/,''),side=k=>/^[a-z]/.test(k)?String(k)[0]:'',gen=k=>Math.floor(Math.log2(num(k)));
const KD=F.KD||{},core=k=>num(k)===1,parents=k=>KD[k]||[2*num(k),2*num(k)+1].map(n=>side(k)+n),kids=k=>parents(k).filter(q=>by[q]);
const LN=[['arnold','Arnold','#ee8a60'],['undeutsch','Undeutsch','#d5cf5c'],['annestrand','Annestrand','#7fb4f7'],['lee','Lee','#3fb79a'],['hillman','Hillman','#f08fb8'],['werstler','Werstler','#b99af0']];
const branch=k=>{const s=side(k);let n=num(k);while(n>3)n>>=1;return s==='h'?(n===3?'werstler':'hillman'):s==='k'?(n===3?'lee':'annestrand'):n===3?'undeutsch':'arnold'};
// families the reader has switched off. At least one always stays on. A first visit starts without Elizabeth's side
const HK='tree-hidden-2',TOP={'':['h2','h3','k2','k3','2','3'],h1:['h2','h3'],k1:['k2','k3'],1:['2','3']};let HF=new Set(['hillman','werstler']);try{HF=new Set((JSON.parse(localStorage.getItem(HK)||'null')||[...HF]).filter(f=>LN.some(l=>l[0]===f)));if(HF.size>=LN.length)HF.clear()}catch(e){}
const tops=r=>{const all=TOP[r].filter(k=>by[k]),on=all.filter(k=>!HF.has(branch(k)));return on.length?on:all};
// one rule for every view: show a thing if anybody it is about belongs to a family that is on
const fams=k=>k==='1'?['arnold','undeutsch']:k==='k1'?['annestrand','lee']:k==='h1'?['hillman','werstler']:core(k)?['arnold','undeutsch','hillman','werstler']:[branch(k)],shows=ps=>ps.some(k=>fams(String(k)).some(f=>!HF.has(f)));
// ---- the layout. Everyone in a ring gets the same width. root is '' for Tim and Kelly together, '1' or 'k1' for one of them, or anybody's number
const R0=132,RT=[0,118,112,104,100,96,92,90,88,86,86,84,84,82,82,82,82,82],rad=g=>{let r=R0;for(let i=1;i<g;i++)r+=RT[i];return r};
const T=Math.PI*2,CH=36,STEM=24,MINW=25,cell={},cells=[],MV=F.MV||{};
let mid=-Math.PI/2,root='',RMAX=0,RUN=[],OUT=[],BB=[0,0,0,0];const LB=30;
// someone already on the tree in another place: the second spot points back to the first
const SM=F.SAME||{};
const real=k=>!!by[k];
function build(){mid=root&&innerWidth>820?-Math.PI:-Math.PI/2;cells.length=0;for(const k in cell)delete cell[k];
  let row=[],slots,strict=true,g=1;
  const add=(k,a0,a1,sh,from)=>{const q=!real(k),mv=q?0:MV[k]?CH:0,r=rad(g)+sh+mv,c={k:q?'?'+k:k,q,same:q&&SM[k]||'',g,a0,a1,sh:sh+mv,r0:r,r1:r+RT[g],am:(a0+a1)/2,from};cells.push(c);cell[c.k]=c;if(!q)row.push(c)};
  const pair=k=>{const p=parents(k);return p.some(q=>real(q)||SM[q])?p:null};
  if(TOP[root]){const t=tops(root);slots=t.length;t.forEach((k,i)=>add(k,mid+T*i/slots,mid+T*(i+1)/slots,0))}
  else{slots=2;const p=pair(root);if(p)p.forEach((k,i)=>add(k,mid+T*i/2,mid+T*(i+1)/2,0))}
  while(row.length){const was=row.map(c=>[c,pair(c.k)]).filter(x=>x[1]);row=[];g++;slots*=2;if(!was.length||!RT[g])break;
    const rr=rad(g)+Math.max(...was.map(x=>x[0].sh)),w0=T/slots;if(strict&&w0<MINW/rr)strict=false;
    if(strict)for(const[c,p]of was){add(p[0],c.a0,c.am,c.sh);add(p[1],c.am,c.a1,c.sh)}
    else{// far out, each couple keeps a readable width and a short line ties it to its child
      const w=Math.min(MINW/rr,T*.94/(was.length*2.12)),sep=w*2.12,B=[];was.forEach(([c],i)=>{B.push({s:c.am-i*sep,n:1});while(B.length>1&&B[B.length-2].s/B[B.length-2].n>B[B.length-1].s/B[B.length-1].n){const b=B.pop(),a=B[B.length-1];a.s+=b.s;a.n+=b.n}});
      let i=0;for(const b of B)for(let j=0;j<b.n;j++,i++){const[c,p]=was[i],m=Math.max(mid+w,Math.min(mid+T-w-(was.length-1)*sep,b.s/b.n))+i*sep;add(p[0],m-w,m,c.sh+STEM,c);add(p[1],m,m+w,c.sh+STEM,c)}}}
  RMAX=Math.max(R0,...cells.map(c=>c.r1));
  const edge=(k,i)=>{let c=cell[k];for(;;){const n=parents(c.k).map(q=>cell[q]||cell['?'+q])[i];if(!n||n.q||n.from)return c.r1;c=n}};
  RUN=[];for(const c of cells.filter(c=>MV[c.k]).sort((x,y)=>x.r0-y.r0||x.a0-y.a0)){const l=RUN[RUN.length-1],[o,t,no]=MV[c.k];if(l&&l.t===t&&Math.abs(l.r-c.r0)<1&&Math.abs(l.a1-c.a0)<1e-6){l.a1=c.a1;l.e1=edge(c.k,1)}else RUN.push({b:branch(c.k),o,t,no,r:c.r0,a0:c.a0,a1:c.a1,e0:edge(c.k,0),e1:edge(c.k,1)})}
  for(const q of RUN){const m=q.t.match(/^(.*) to ([^,]+),? ?(.*)$/);q.alt=[q.t,...(m?['To '+m[2]+(m[3]?', '+m[3]:''),'To '+m[2]]:[])]}
  OUT=[];for(const r of [...RUN,...(cell.k13?[{b:'lee',o:'Georgia',a0:cell.k13.a0,a1:cell.k13.a1}]:[])].sort((x,y)=>x.a0-y.a0)){if(r.no)continue;if(r.t&&RUN.some(q=>q!==r&&q.r<r.r&&q.o===r.o&&q.a0<=r.a0+1e-6&&q.a1>=r.a1-1e-6))continue;if(r.t&&RUN.filter(q=>q.r>r.r&&q.o!==r.o&&q.a0>=r.a0-1e-6&&q.a1<=r.a1+1e-6).reduce((a,q)=>a+q.a1-q.a0,0)>.9*(r.a1-r.a0))continue;const l=OUT[OUT.length-1];if(l&&l.o===r.o&&l.b===r.b&&r.a0-l.a1<.13)l.a1=Math.max(l.a1,r.a1);else OUT.push({b:r.b,o:r.o,a0:r.a0,a1:r.a1})}
  const z=R0+20;BB=[-z,-z,z,z];for(const c of cells)for(let i=0;i<=6;i++){const a=c.a0+(c.a1-c.a0)*i/6;BB[0]=Math.min(BB[0],Math.cos(a)*(c.r1+LB));BB[2]=Math.max(BB[2],Math.cos(a)*(c.r1+LB));BB[1]=Math.min(BB[1],Math.sin(a)*(c.r1+LB));BB[3]=Math.max(BB[3],Math.sin(a)*(c.r1+LB))}}
build();
// ---- words: the largest type that fits, along the ring or across it
const FT='"Libre Caslon Text",Georgia,serif',mw={},ms=(t,w=400)=>mw[w+t]??=(X.font=`${w} 100px ${FT}`,X.measureText(t).width/100);
const short=p=>{const w=p[2].replace(/ (Jr|Sr)\./,'\u00a0$1.').split(' '),s=w.pop();let g='';const v=/^(von|van|de)$/i.test(w[w.length-1]||'')?w.pop()+' ':'';g=w[0]||'';if((w[1]||'').length+g.length<10&&w[1]&&w.length===2)g+=' '+w[1];return[g,v+s]};
const NMX={2:['Kevin','Arnold'],3:['Barbara','Undeutsch']};const CTR={'1':'Tim',k1:'Kelly',h1:'Elizabeth'};
// the middle: each name there opens its own card. The children sit under Tim or Elizabeth, never under Kelly
const CO={},chips=()=>{const c=Object.keys(KD).map((k,i,a)=>({k,x:(i-(a.length-1)/2)*58,y:46,w:52,h:25,t:by[k][1]}));if(root==='')return[{k:'1',x:-60,y:-26,t:'Tim',f:31},{k:'k1',x:62,y:-26,t:'Kelly',f:31},...c.map(q=>({...q,x:q.x-61,y:34,cap:1})),...(HF.has('hillman')&&HF.has('werstler')?[]:[{k:'h1',x:-54,y:64,w:84,h:25,t:'Elizabeth'}])];return root==='1'||root==='h1'?[{k:root,x:0,y:-26,t:CTR[root],f:31},...c]:[]};
const nm=c=>{const p=by[c.k];if(['2','3','k2','k3'].includes(c.k))return[c.k==='3'?'Barbara':c.k==='2'?'Kevin':p[2].split(' ')[0],c.k==='3'?'Undeutsch':p[2].split(' ').pop()];return short(p)};
const yrs=p=>p[3].replace(/^born about /,'b. c. ').replace(/^about /,'c. ').replace(/^born /,'b. ').replace(/^died /,'d. ').replace(/, died.*$/,'');
const fit=()=>{for(const c of cells){if(c.q){c.rm=(c.r0+c.r1)/2;c.arc=(c.a1-c.a0)*c.rm;c.tx={f:Math.min(46,c.arc*.55,(c.r1-c.r0)*.5),mode:c.arc>c.r1-c.r0?'t':'r',l:['?']};if(c.same){const l=[by[c.same][2].split(' ')[0],'again'],t=c.tx.mode==='t',m=Math.max(...l.map(q=>ms(q)));c.tx.l=l;c.tx.f=Math.min(15,(t?c.arc:c.r1-c.r0)*.8/m,(t?c.r1-c.r0:c.arc)*.82/2.36)}continue}const[g,s]=nm(c),y=yrs(by[c.k]),am=(c.a0+c.a1)/2,rm=(c.r0+c.r1)/2,arc=(c.a1-c.a0)*rm,th=c.r1-c.r0,cap=c.g<2?31:c.g<3?27:c.g<5?19:15,best={f:0};
  const one=[(g+' '+s).trim()],two=s?[g,s]:one;for(const[mode,w,h]of[['t',arc*.84,th*.82],['r',th*.88,arc*.88]])for(const l of[two,one]){const ls=y?l.length+.72:l.length,m=Math.max(...l.map(t=>ms(t)),ms(y)*.62),wd=mode==='t'?w:w;let f=Math.min(wd/m,h/(ls*1.18),cap);if(f>best.f+.01)Object.assign(best,{f,mode,l})}
  Object.assign(c,{tx:best,yr:y,am,rm,arc})}};
// ---- camera
let cam={x:0,y:0,s:.2},goal=null,sel=null,hov=null,mode='fam',dpr=1,w=0,h=0,vel=null,shown=0;const seen=new Set();
const view=()=>{const p=document.body.classList.contains('open')&&innerWidth>820;return{l:0,t:innerWidth>820?(root?128:66):(root?166:56),r:p?460:0,b:innerWidth>820?72:(document.body.classList.contains('open')?h*.5:70)}};
const whole=()=>{const v=view(),aw=w-v.l-v.r,ah=h-v.t-v.b,s=Math.max(.03,Math.min(1.15,(aw-30)/(BB[2]-BB[0]),(ah-(w>820?40:60))/(BB[3]-BB[1])));return{x:(BB[0]+BB[2])/2-((v.l-v.r)/2)/s,y:(BB[1]+BB[3])/2-((v.t-v.b)/2)/s,s}};
const home=()=>{if(w>820){const a=whole();if(!KD[root])return a;const v=view(),s=Math.max(a.s,Math.min(w-v.r,h-v.t-v.b)/(2*rad(7)));return{x:v.r/2/s,y:(v.b-v.t)/2/s,s}}const s=Math.min(w/(2*Math.min(rad(4),RMAX)+30),.62);return{x:0,y:10/s,s}};
let raf=0,t0=0;const kick=()=>{if(!raf)raf=requestAnimationFrame(tick)};
const fly=(to,ms=750)=>{if(calm||document.hidden){cam={...to};goal=null;return kick()}goal={a:{...cam},b:to,t:performance.now(),ms};vel=null;kick()};
const ease=t=>t<.5?4*t*t*t:1-(-2*t+2)**3/2;
function tick(now){raf=0;let more=false;if(goal){const t=Math.min(1,(now-goal.t)/goal.ms),e=ease(t),{a,b}=goal;const ls=Math.log(a.s)+(Math.log(b.s)-Math.log(a.s))*e;cam.s=Math.exp(ls);const q=Math.abs(b.s-a.s)<1e-6?e:(1/cam.s-1/a.s)/(1/b.s-1/a.s);cam.x=a.x+(b.x-a.x)*(isFinite(q)?q:e);cam.y=a.y+(b.y-a.y)*(isFinite(q)?q:e);if(t<1)more=true;else goal=null}
  if(vel){cam.x-=vel.x/cam.s;cam.y-=vel.y/cam.s;vel.x*=.93;vel.y*=.93;if(Math.hypot(vel.x,vel.y)>.3)more=true;else vel=null}
  if(shown<1){shown=calm?1:Math.min(1,(now-t0)/1100);more=shown<1||more}
  draw();if(more)kick()}
const cl=()=>{const m=RMAX;cam.x=Math.max(-m,Math.min(m,cam.x));cam.y=Math.max(-m,Math.min(m,cam.y))};
const smin=()=>whole().s*.8,zoom=(k,px=w/2,py=h/2,an)=>{const s=Math.max(smin(),Math.min(7,cam.s*k)),wx=cam.x+(px-w/2)/cam.s,wy=cam.y+(py-h/2)/cam.s,to={x:wx-(px-w/2)/s,y:wy-(py-h/2)/s,s};if(an)fly(to,320);else{goal=null;cam=to;cl();kick()}};
// ---- colour
const mix=(a,b,t)=>{const p=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),x=p(a),y=p(b);return`rgb(${x.map((v,i)=>Math.round(v+(y[i]-v)*t))})`};
const ev=k=>F.E[k]||(F.REC[k]?[2,'R']:[1,'t']),LVC={3:'#f2cf72',2:'#cfa270',1:'#8fa398'},NK='#6f8d82';
const MB=new Set(F.MB||[]);
// how well proved the link from this person to their child is: 4 proven, 3 probable, 2 possible, 1 unresolved
const GR=F.GR||{},GN=['Disproven','Unresolved','Possible','Probable','Proven'],PC={4:'#f2cf72',3:'#cfa86a',2:'#9d8468',1:'#5f7368',0:'#c2705f'},DASH={3:[6,4,1.7,.3],2:[2.8,3.6,1.5,.22],1:[1.5,4.4,1.4,.15]};
const grade=k=>GR[k]?GR[k][0]:null;
let CKD=new Set();try{CKD=new Set(JSON.parse(localStorage.getItem('tree-checked')||'null')||F.CK||[])}catch(e){CKD=new Set(F.CK||[])}
const setCk=(k,on)=>{on?CKD.add(k):CKD.delete(k);try{localStorage.setItem('tree-checked',JSON.stringify([...CKD]))}catch(e){}};
const fill=c=>tint(c.k);
const line=()=>{const s=new Set();if(sel){let k=sel;while(k!==root){if(cell[k])s.add(k);if(core(k))break;k=side(k)+(num(k)>>1)}}return s};
const nrec=k=>C.docs.filter(d=>d.g!=='The places'&&d.g!=='Sources'&&d.p.includes(k)).length,NR=Object.fromEntries(Object.keys(by).map(k=>[k,nrec(k)])),HD=new Set(Object.keys(by).filter(k=>NR[k]));
// ---- what the colours can mean
const TR=F.TR||{},SEQ=['#fdf0cd','#f8d592','#f0b465','#e2914f','#c97348'],bin=(v,...e)=>v==null?null:String(e.filter(x=>v>=x).length);
const age=k=>{const m=by[k][3].match(/^(\d{4})–(\d{4})$/),x={48:34,19:95,30:40,33:87,22:102}[k];if(x)return x;if(!m)return null;let a=m[2]-m[1];const fd=F.FD[k];if(fd&&fd.every(q=>/^[A-Z][a-z]{2} \d+, \d{4}$/.test(q))){const[b,d]=fd.map(q=>new Date(q));a=d.getFullYear()-b.getFullYear()-(d.getMonth()*32+d.getDate()<b.getMonth()*32+b.getDate()?1:0)}return a};
const byear=k=>{const m=by[k][3].match(/^(?:born (?:about )?|about )?(\d{4})/);return m&&!/^(died|married|living)/.test(by[k][3])?+m[1]:null};
const cat=(f,p)=>({cats:p.map(([a,c])=>[a,a,c]),of:k=>TR[k]&&TR[k][f]||null}),seq=(ls,of,cs=SEQ)=>({cats:ls.map((l,i)=>[String(i),l,cs[i]]),of});
// faith comes from data/parishes.json. Colors were picked to stay apart for color-blind readers too. The two Lutheran churches share a blue
const PAR=window.ATLAS?.parishes||[],FAITH=[['catholic','Catholic','#f3ca1a'],['lutheran','Lutheran','#158dec'],['swedish','Church of Sweden','#88b3fd'],['united','Protestant, united','#9dd1b8'],['evangelical','Protestant, not sure which','#a4fd91'],['reformed','Reformed','#ff9967'],['anglican','Church of England','#d28cbd'],['methodist','Methodist','#e6bdff'],['baptist','Baptist','#be7b02'],['other','Another church','#e9fbea']],faithName=f=>FAITH.find(q=>q[0]===f)[1],
 faiths=k=>{const f=(window.ATLAS?.faith[k]||[]).map(faithName);return f.length>1?`The records name ${f.length===2?'two':f.length} kinds of church: ${f.slice(0,-1).join(', ')} and ${f.at(-1)}. The circle shows ${f[0]}, from the record closest to birth.`:''};
const MODES=[
 {id:'fam',n:'Family',d:'One color for each family',cats:LN,of:branch,all:1},
 {id:'born',n:'Birthplace',d:"Today's borders",...cat('b',[['Germany','#f0c04c'],['Sweden','#7fb4f7'],['England','#ee7f57'],['United States','#57c08a'],['Poland','#c58bea'],['Ireland','#d8d3c0'],['Scotland','#a9b7c9'],['Austria','#e58aa2'],['Ukraine','#e8a0d8'],['Canada','#4cc3d9'],['Brazil','#9ad17f'],['France','#d98cc0'],['Netherlands','#ff9b3d'],['Switzerland','#d9534f']])},
 {id:'year',n:'When they were born',...seq(['Before 1700','1700 to 1799','1800 to 1849','1850 to 1899','1900 or later'],k=>bin(byear(k),1700,1800,1850,1900),[...SEQ].reverse())},
 {id:'age',n:'Age at death',...seq(['Under 50','50 to 64','65 to 74','75 to 84','85 or older'],k=>bin(age(k),50,65,75,85))},
 {id:'kids',n:'Number of children',d:'As many as we know of',...seq(['2 or 3','4 or 5','6 or 7','8 or 9','10 or more'],k=>bin(TR[k]?.n,4,6,8,10))},
 {id:'order',n:'Birth order',d:'Among the brothers and sisters we know of',cats:[['a','Oldest','#f0c04c'],['m','In the middle','#7fb4f7'],['z','Youngest','#ee7f57']],of:k=>{const o=TR[k]?.o;return o?o[0]===1?'a':o[0]===o[1]?'z':'m':null}},
 {id:'work',n:'Work',...cat('w',[['Farming','#8cc46a'],['Trades and crafts','#f0b04c'],['Office, business, school','#7fb4f7'],['Factory and labor','#ee7f57'],['Milling','#e9dfb8'],['Household service','#c58bea'],['Military','#4cc3d9'],['Church and mission','#e9a0d8']])},
 {id:'cause',n:'Cause of death',...cat('c',[['Heart and circulation','#ee7f57'],['Tuberculosis','#c58bea'],['Lungs, pneumonia, flu','#7fb4f7'],['Old age','#e9dfb8'],['Cancer','#57c08a'],['Kidney disease','#f0c04c'],['Meningitis','#4cc3d9'],['Suicide','#e58aa2']])},
 ...(PAR.length?[{id:'faith',n:'Faith',d:'From church and civil records, never from a country or a name. A few are only possible: the person\'s page says which',none:'No church record yet',cats:FAITH.filter(f=>PAR.some(p=>p.faith===f[0])),of:k=>window.ATLAS.faith[k]?.[0]||null}]:[]),
 {id:'recs',n:'Records we hold',none:'None yet',...seq(['1','2','3 or 4','5 or more'],k=>NR[k]?bin(NR[k],2,3,5):null)},
 {id:'proof',n:'How well proved',d:'The link from each person to their child',cats:[['4','Proven',PC[4]],['3','Probable',PC[3]],['2','Possible',PC[2]],['1','Unresolved',PC[1]]],of:k=>GR[k]?String(GR[k][0]):null,all:1},
 {id:'sure',n:'How sure we are',d:'What we hold about the person, not the link',cats:[['3','Documented',LVC[3]],['2','Partly documented',LVC[2]],['1','Online tree or family memory only',LVC[1]]],of:k=>String(ev(k)[0]),all:1}];
const MD=Object.fromEntries(MODES.map(m=>[m.id,m]));let CC={};try{CC=JSON.parse(localStorage.getItem('tree-colors')||'{}')||{}}catch(e){}
const hue=(m,c)=>CC[m]&&CC[m][c]||MD[m].cats.find(q=>q[0]===c)[2],tint=(k,m=mode)=>{const c=MD[m].of(k);return c==null?NK:hue(m,c)},word=(k,m=mode)=>{const c=MD[m].of(k),l=c!=null&&MD[m].cats.find(q=>q[0]===c)[1];if(!l)return'';return m==='age'?'lived to '+age(k):m==='born'?'born in '+(l==='United States'||l==='Netherlands'?'the '+l:l):m==='kids'?TR[k].n+' children that we know of':m==='recs'?NR[k]+(NR[k]>1?' records':' record'):m==='order'?`number ${TR[k].o[0]} of ${TR[k].o[1]}`:m==='year'||m==='fam'?'':l};
const setHue=(m,c,v)=>{if(v)(CC[m]??={})[c]=v;else delete CC[m];try{localStorage.setItem('tree-colors',JSON.stringify(CC))}catch(e){}kick()};
const PH=new Set(C.photos.map(String)),img={};PH.forEach(n=>{const i=new Image;i.onload=kick;i.src=`photos/${n}.jpg`;img[n]=i});
const arcText=(t,r,a,f,flip)=>{const ft=X.font;ms(t);for(const ch of t)ms(ch);X.font=ft;const tw=ms(t)*f;let x=a+(flip?1:-1)*tw/2/r;for(const ch of t){const cwid=ms(ch)*f,m=x+(flip?-1:1)*cwid/2/r;X.save();X.rotate(m+Math.PI/2+(flip?Math.PI:0));X.translate(0,flip?r:-r);X.fillText(ch,0,0);X.restore();x+=(flip?-1:1)*cwid/r}};
function draw(){
  if(w<1||h<1||!(cam.s>.01))return;
  X.setTransform(dpr,0,0,dpr,0,0);X.clearRect(0,0,w,h);const s=cam.s;X.translate(w/2-cam.x*s,h/2-cam.y*s);X.scale(s,s);
  const vx0=cam.x-w/2/s,vx1=cam.x+w/2/s,vy0=cam.y-h/2/s,vy1=cam.y+h/2/s,on=line(),dim=sel&&on.size;let near=1e9;{const cx=Math.max(vx0,Math.min(0,vx1)),cy=Math.max(vy0,Math.min(0,vy1));near=Math.hypot(cx,cy)}const far=Math.max(...[[vx0,vy0],[vx1,vy0],[vx0,vy1],[vx1,vy1]].map(p=>Math.hypot(...p)));
  const gap=1.3/s,vis=[];
  for(const c of cells){const p=shown<1?Math.max(0,Math.min(1,shown*2.1-(c.g/15)*1.1)):1;if(p<=0)continue;if(c.r0>far||c.r1<near)continue;
    // skip cells well off screen
    const bx=[c.a0,c.am,c.a1].flatMap(a=>[[Math.cos(a)*c.r0,Math.sin(a)*c.r0],[Math.cos(a)*c.r1,Math.sin(a)*c.r1]]);if(c.a1-c.a0<1.5&&(bx.every(q=>q[0]<vx0)||bx.every(q=>q[0]>vx1)||bx.every(q=>q[1]<vy0)||bx.every(q=>q[1]>vy1)))continue;
    const g0=Math.min((c.a1-c.a0)*.2,gap/2/c.r0),g1=Math.min((c.a1-c.a0)*.2,gap/2/c.r1),rr=c.r0+(c.r1-c.r0)*(p<1?ease(p):1)-gap;
    if(c.from){const q=c.from,a=(c.a0<q.am&&c.a1>q.am+1e-9||1)&&c.a1;if(!(+c.k.replace(/\D/g,'')%2)){X.globalAlpha=(dim?.35:.8)*p;X.strokeStyle='#f3e3b8';X.lineWidth=1.3/s;X.beginPath();X.moveTo(Math.cos(q.am)*(q.r1+1),Math.sin(q.am)*(q.r1+1));X.lineTo(Math.cos(a)*(q.r1+STEM-2),Math.sin(a)*(q.r1+STEM-2));if(c.r0>q.r1+STEM)X.lineTo(Math.cos(a)*c.r0,Math.sin(a)*c.r0);X.stroke()}}
    X.beginPath();X.arc(0,0,rr,c.a0+g1,c.a1-g1);X.arc(0,0,Math.max(0,c.r0),c.a1-g0,c.a0+g0,true);X.closePath();
    if(c.q){const z=3/s,aa=Math.min((c.a1-c.a0)*.12,z/c.r0);X.globalAlpha=(dim?.3:.6)*p;X.beginPath();X.arc(0,0,c.r1-z-gap,c.a0+aa,c.a1-aa);X.arc(0,0,c.r0+z,c.a1-aa,c.a0+aa,true);X.closePath();X.setLineDash([5/s,4/s]);X.lineWidth=1.3/s;X.strokeStyle='#dfe9dd';X.stroke();X.setLineDash([]);if(c===hov){X.globalAlpha=.12;X.fillStyle='#fff';X.fill()}X.globalAlpha=1;if(p===1)vis.push(c);continue}
    X.globalAlpha=(dim&&!on.has(c.k)?.34:1)*p;X.fillStyle=fill(c);const gq=grade(c.k),dsh=gq!=null&&DASH[gq];if(dsh){const al=X.globalAlpha,z=2.2/s;X.globalAlpha=al*dsh[3];X.fill();X.globalAlpha=Math.min(1,al*1.25);X.save();X.beginPath();X.arc(0,0,rr-z,c.a0+g1+Math.min((c.a1-c.a0)*.15,z/c.r1),c.a1-g1-Math.min((c.a1-c.a0)*.15,z/c.r1));X.arc(0,0,c.r0+z,c.a1-g0-Math.min((c.a1-c.a0)*.15,z/c.r0),c.a0+g0+Math.min((c.a1-c.a0)*.15,z/c.r0),true);X.closePath();X.setLineDash([dsh[0]/s,dsh[1]/s]);X.lineWidth=dsh[2]/s;X.strokeStyle=fill(c);X.stroke();X.restore();X.beginPath();X.arc(0,0,rr,c.a0+g1,c.a1-g1);X.arc(0,0,c.r0,c.a1-g0,c.a0+g0,true);X.closePath()}else X.fill();if(c===hov||c.k===sel){X.globalAlpha=1;X.fillStyle=c.k===sel?'#fff6df':'#ffffff55';X.fill()}X.globalAlpha=1;if(p===1)vis.push(c)}
  // moves: a fine line around the older country, with the words set into it
  if(shown>=1){const lw=1.5/s,al=dim?.35:.9;X.lineCap='round';X.strokeStyle=X.fillStyle='#f3e3b8';X.textAlign='center';X.textBaseline='middle';
    for(const q of RUN){const r=q.r-CH/2,arc=(q.a1-q.a0)*r,{t:tt,f}=q.alt.map(t=>({t,f:Math.min(25,24/s,arc*.86/ms(t))})).reduce((a,b)=>a.f*s>=9?a:b.f>a.f?b:a),px=f*s,show=px>=6.5,am=(q.a0+q.a1)/2,h=ms(tt)*f/2/r+.35*f/r,ga=Math.min(.004,(q.a1-q.a0)*.04);if(!show)continue;X.globalAlpha=al;X.lineWidth=lw;
      X.beginPath();X.moveTo(Math.cos(q.a0+ga)*q.e0,Math.sin(q.a0+ga)*q.e0);X.lineTo(Math.cos(q.a0+ga)*r,Math.sin(q.a0+ga)*r);if(h&&h<(q.a1-q.a0)/2-ga){X.arc(0,0,r,q.a0+ga,am-h);X.moveTo(Math.cos(am+h)*r,Math.sin(am+h)*r);X.arc(0,0,r,am+h,q.a1-ga)}else if(!h)X.arc(0,0,r,q.a0+ga,q.a1-ga);else X.moveTo(Math.cos(q.a1-ga)*r,Math.sin(q.a1-ga)*r);X.lineTo(Math.cos(q.a1-ga)*q.e1,Math.sin(q.a1-ga)*q.e1);X.stroke();
      if(show){X.font=`${f}px ${FT}`;const fl=Math.sin(am)>.02;arcText(tt,r,am,f,fl)}}
    // the names of the places people came from, around the edge
    if(s<1.5){const f=Math.min(44,17/s),took=[];for(const q of [...OUT].sort((a,b)=>(b.a1-b.a0)-(a.a1-a.a0))){const tw=ms(q.o)*f;let best=null;for(let i=0;i<=24;i++){const c=q.a0+(q.a1-q.a0)*i/24;let R=0;for(let n=0;n<3;n++){const hw=tw/2/Math.max(R||700,300)+.012;R=Math.max(...cells.filter(x=>x.a1>c-hw&&x.a0<c+hw).map(x=>x.r1))}const hw=tw/2/R,over=Math.max(0,q.a0-(c-hw))+Math.max(0,c+hw-q.a1),sc=R+over*5000+Math.abs(i-12)*2;if(!best||sc<best.sc)best={sc,R,c}}
      X.globalAlpha=dim?.35:.95;X.font=`${f}px ${FT}`;{let R=best.R+f*.95;/* another family's boxes can push a name far from its own people: leave it out then */const own=Math.max(0,...cells.filter(x=>!x.q&&branch(x.k)===q.b&&x.a1>q.a0-.03&&x.a0<q.a1+.03).map(x=>x.r1));if(best.R>own+140)continue;const hw=()=>tw/2/R+.02,hit=()=>took.some(t=>Math.abs(t.R-R)<f*1.25&&Math.abs(t.c-best.c)<t.h+hw());for(let n=0;n<3&&hit();n++)R+=f*1.3;if(hit())continue;took.push({R,c:best.c,h:hw()});arcText(q.o,R,best.c,f,Math.sin(best.c)>.02)}}}X.globalAlpha=1}
  // people
  X.textAlign='center';X.textBaseline='middle';
  for(const c of vis){const f=c.tx.f,px=f*s;if(px<5.6)continue;const al=Math.min(1,(px-5.6)/2.2)*(dim&&!on.has(c.k)?.5:1);X.globalAlpha=al;X.fillStyle=c.q||DASH[grade(c.k)]&&c.k!==sel?'#f8efd8':'#24170c';const wide=c.tx.mode==='t',l=c.tx.l,yo=c.yr&&px>8.2?1:0,ph=PH.has(c.k)&&img[c.k].naturalWidth&&(wide?(c.r1-c.r0)*s>60:c.arc*s>17&&(c.r1-c.r0)*s>70);
    const lh=f*1.16,H=l.length*lh+(yo?f*.86:0);
    if(wide){const flip=Math.sin(c.am)>.02,big=ph?Math.min((c.r1-c.r0)*.4,(c.arc)*.32,30):0;const span=H+big*1.1,top=c.rm+span/2;let r=flip?c.rm-span/2:top;const step=flip?1:-1;
      if(ph){const pr=r+step*big/2;X.save();X.rotate(c.am+Math.PI/2+(flip?Math.PI:0));X.translate(0,flip?pr:-pr);X.beginPath();X.arc(0,0,big/2,0,7);X.save();X.clip();const im=img[c.k],q=Math.min(im.naturalWidth,im.naturalHeight);X.drawImage(im,(im.naturalWidth-q)/2,0,q,q,-big/2,-big/2,big,big);X.restore();X.restore();r+=step*big*1.12}
      l.forEach((t,i)=>{X.font=`${f}px ${FT}`;const q=r+step*lh/2;arcText(t,q,c.am,f,flip);r+=step*lh});if(yo){X.globalAlpha=al*.72;X.font=`${f*.62}px ${FT}`;const q=r+step*f*.42,ff=f*.62;arcText(c.yr,q,c.am,ff,flip)}}
    else{X.save();X.rotate(c.am);X.translate(c.rm,0);if(Math.cos(c.am)<0)X.rotate(Math.PI);const W=(c.r1-c.r0)*.92,big=ph?Math.min(c.arc*.8,W*.3,34):0,room=W-big*1.15,tw=Math.max(...l.map(t=>ms(t)))*f,k=ph&&tw>room?room/tw:1,dx=ph?big*.58:0;if(ph){const im=img[c.k],q=Math.min(im.naturalWidth,im.naturalHeight),px0=-W/2+big/2;X.save();X.beginPath();X.arc(px0,0,big/2,0,7);X.clip();X.drawImage(im,(im.naturalWidth-q)/2,0,q,q,px0-big/2,-big/2,big,big);X.restore()}let y=-H*k/2;l.forEach(t=>{X.font=`${f*k}px ${FT}`;X.fillText(t,dx,y+lh*k/2);y+=lh*k});if(yo){X.globalAlpha=al*.72;X.font=`${f*k*.62}px ${FT}`;X.fillText(c.yr,dx,y+f*k*.38)}X.restore()}
    X.globalAlpha=1}
  // a small pale mark on people whose records we hold
  for(const c of vis)if(HD.has(c.k)&&c.arc*s>7){const near=c.arc<40?3.6:0,a=c.a1-(near?near/c.r1:Math.min(.35*(c.a1-c.a0),9/c.r1/Math.max(.55,Math.min(1,s)))),r=c.r1-(near||8/Math.max(.55,Math.min(1,s)));X.globalAlpha=dim&&!on.has(c.k)?.4:1;X.beginPath();X.arc(Math.cos(a)*r,Math.sin(a)*r,near?Math.min(1.5,2.6/s):Math.max(1.9/s,Math.min(3.4,2.6/s)),0,7);X.fillStyle='#fffdf4';X.fill();X.globalAlpha=1}
  if(sel){const k=[...on];X.strokeStyle='#fff6df';X.lineWidth=2.4/s;k.forEach(q=>{const c=cell[q];X.beginPath();X.arc(0,0,Math.max(0,c.r1-gap),c.a0,c.a1);X.arc(0,0,Math.max(0,c.r0),c.a1,c.a0,true);X.closePath();X.stroke()})}
  // the middle
  X.beginPath();X.arc(0,0,R0-gap,0,7);X.fillStyle='#f6ecd2';X.fill();X.fillStyle='#24170c';X.font=`31px ${FT}`;const mc=chips(),one=(mc.length?null:CTR[root]?[CTR[root]]:root?[...(NMX[root]||short(by[root])),yrs(by[root])].filter(Boolean):null);if(one){const f=Math.min(31,R0*1.62/Math.max(...one.slice(0,2).map(t=>ms(t)))),H=one.length*f*1.12;one.forEach((t,i)=>{const y=i===2||/\d{4}/.test(t);X.font=`${y?18:f}px ${FT}`;X.fillText(t,0,-H/2+f*.56+i*f*1.1)})}
  if(root===''){X.strokeStyle='#cdb98c';X.lineWidth=1;X.beginPath();X.moveTo(0,-64);X.lineTo(0,64);X.stroke()}
  for(const q of mc){const h=hov&&hov.core===q.k||sel===q.k;if(q.f){X.fillStyle=h?'#a63a22':'#24170c';X.font=`${q.f}px ${FT}`;X.fillText(q.t,q.x,q.y)}else if(q.h*s>7){X.fillStyle=h?'#e9b85c':'#e6d7af';X.beginPath();X.roundRect(q.x-q.w/2,q.y-q.h/2,q.w,q.h,q.h/2);X.fill();X.fillStyle='#24170c';X.font=`15px ${FT}`;X.fillText(q.t,q.x,q.y+.5)}}
  if(mc.some(q=>q.cap)&&s>.42){X.fillStyle='#6b5636';X.font=`italic 12.5px ${FT}`;X.fillText("Tim's children",-61,10)}else if((root==='1'||root==='h1')&&s>.42){X.fillStyle='#6b5636';X.font=`italic 12.5px ${FT}`;X.fillText('children',0,20)}
  document.getElementById('zl').textContent=Math.round(cam.s*100)+'%'}
const at=(px,py)=>{const x=cam.x+(px-w/2)/cam.s,y=cam.y+(py-h/2)/cam.s,r=Math.hypot(x,y);if(r<R0){const q=chips().find(q=>q.w&&q.h*cam.s>13&&Math.abs(x-q.x)<q.w/2+3&&Math.abs(y-q.y)<q.h/2+3),k=q?q.k:root||(x<0?'1':'k1');return CO[k]??={core:k}}let a=Math.atan2(y,x);while(a<mid)a+=T;while(a>=mid+T)a-=T;if(r>RMAX)return;const rn=RUN.find(q=>r>q.r-CH&&r<q.r&&a>=q.a0&&a<q.a1);if(rn)return{run:rn};return cells.find(c=>r>=c.r0&&r<c.r1&&a>=c.a0&&a<c.a1)};
const focus=(k,ms)=>{let c=cell[k];if(!c&&(k===root||core(k)))return fly(home());if(!c&&by[k]){if(HF.has(branch(k)))setHid(branch(k),false);if(!cell[k])setRoot('',1);c=cell[k]}if(!c)return;const v=view(),aw=w-v.l-v.r,ah=h-v.t-v.b,need=Math.max(17/Math.max(.5,c.tx.f),.5),s=Math.max(smin(),Math.min(4.5,Math.max(need,Math.min(cam.s,need*1.6)),Math.min(aw,ah)/(c.r1-c.r0)/1.3));const x=Math.cos(c.am)*c.rm,y=Math.sin(c.am)*c.rm;fly({x:x-(v.l-v.r)/2/s,y:y-(v.t-v.b)/2/s,s},ms||900)};
const say=n=>{if(n.core){const p=by[n.core];return p[2]+(p[3]?', '+p[3]:'')}if(n.run)return n.run.t;if(n.same){return`${by[n.same][2]} again, already on the tree. Tap to see`}if(n.q){const x=n.k.slice(1),ch=side(x)+(num(x)>>1);return`${by[ch][2]}'s ${num(x)%2?'mother':'father'}: not found yet`}const p=by[n.k],x=word(n.k),t=p[2]+(p[3]?', '+p[3]:'')+(x?' · '+x:'');return n.tx.f*cam.s<11||x?t:''};
let onroot=()=>{};const setRoot=(k,quiet)=>{k=k&&by[k]?k:'';if(k===root)return;root=k;hov=null;build();fit();if(!quiet){shown=0;t0=performance.now();cam=home();goal=null;vel=null}onroot(root);kick()};
// switch a family off or on
let onhide=()=>{};const setHid=(f,off)=>{if(f===null)HF.clear();else if(Array.isArray(f)){HF=new Set(f)}else if(off){if(HF.size<LN.length-1)HF.add(f)}else HF.delete(f);try{localStorage.setItem(HK,JSON.stringify([...HF]))}catch(e){}hov=null;build();fit();cam=home();goal=null;vel=null;shown=1;onhide();kick()};
const size=()=>{const r=cv.parentNode.getBoundingClientRect();if(!r.width)return;const first=!w;w=r.width;h=r.height;dpr=Math.min(2.5,devicePixelRatio||1);cv.width=w*dpr;cv.height=h*dpr;cv.style.width=w+'px';cv.style.height=h+'px';if(first){cam=home();t0=performance.now()}kick()};
// ---- hands
const pts=new Map();let moved=0,pin=0,lastT=0,lt=0;
cv.addEventListener('pointerdown',e=>{document.getElementById('hint').style.opacity=0;cv.setPointerCapture(e.pointerId);pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size===1)moved=0;pin=0;vel=null;goal=null;tip.hidden=true});
cv.addEventListener('pointermove',e=>{const p=pts.get(e.pointerId),b=cv.getBoundingClientRect(),q=[e.clientX,e.clientY];
  if(!p){if(e.pointerType==='touch')return;const c=at(q[0]-b.left,q[1]-b.top),n=c||null,x=n&&say(n);if(n!==hov&&!(n&&n.run&&hov&&hov.run===n.run)){hov=n;kick()}cv.style.cursor=c?'pointer':'grab';if(x){tip.hidden=false;tip.textContent=x;tip.style.transform=`translate(${Math.min(q[0]-b.left,w-150)}px,${q[1]-b.top-44}px) translateX(-50%)`}else tip.hidden=true;return}
  if(pts.size===2){moved=99;pts.set(e.pointerId,q);const[a,c]=[...pts.values()],d=Math.hypot(a[0]-c[0],a[1]-c[1]),m=[(a[0]+c[0])/2-b.left,(a[1]+c[1])/2-b.top];if(pin)zoom(d/pin,m[0],m[1]);pin=d;return}
  const dx=q[0]-p[0],dy=q[1]-p[1];moved+=Math.hypot(dx,dy);pts.set(e.pointerId,q);if(moved>6){cam.x-=dx/cam.s;cam.y-=dy/cam.s;cl();vel=null;lastT=performance.now();cv._v={x:dx,y:dy};kick()}});
const up=e=>{const was=pts.delete(e.pointerId);pin=0;if(!was||pts.size)return;if(moved>6){if(!calm&&moved<99999&&performance.now()-lastT<40&&cv._v&&Math.hypot(cv._v.x,cv._v.y)>2){vel=cv._v;kick()}return}
  if(e.type!=='pointerup')return;const b=cv.getBoundingClientRect(),c=at(e.clientX-b.left,e.clientY-b.top);if(!c){if(performance.now()-lt<320)zoom(2,e.clientX-b.left,e.clientY-b.top,1);lt=performance.now();if(sel)window.App.close();return}if(c.core)return window.App.person(c.core);if(c.same){tip.hidden=true;return window.App.person(c.same)}if(c.run||c.q){tip.hidden=false;tip.textContent=say(c);tip.style.transform=`translate(${Math.max(90,Math.min(e.clientX-b.left,w-150))}px,${e.clientY-b.top-44}px) translateX(-50%)`;return}window.App.person(c.k)};
cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('pointerleave',()=>{if(hov){hov=null;kick()}tip.hidden=true});
cv.addEventListener('wheel',e=>{e.preventDefault();document.getElementById('hint').style.opacity=0;const b=cv.getBoundingClientRect(),d=e.deltaMode?e.deltaY*18:e.deltaY;zoom(Math.exp(-Math.max(-140,Math.min(140,d))*(e.ctrlKey?.012:.0026)),e.clientX-b.left,e.clientY-b.top)},{passive:false});
cv.addEventListener('keydown',e=>{const m={ArrowLeft:[-80,0],ArrowRight:[80,0],ArrowUp:[0,-80],ArrowDown:[0,80]}[e.key];if(m){e.preventDefault();fly({...cam,x:cam.x+m[0]/cam.s,y:cam.y+m[1]/cam.s},200)}else if(e.key==='+'||e.key==='=')zoom(1.5,w/2,h/2,1);else if(e.key==='-')zoom(1/1.5,w/2,h/2,1);else if(e.key==='0')fly(whole())});
new ResizeObserver(size).observe(cv.parentNode);
(document.fonts?.load?Promise.all([document.fonts.load(`20px ${FT}`,'Undeutsch'),document.fonts.load(`italic 20px ${FT}`,'and')]):Promise.resolve()).catch(()=>{}).then(()=>{for(const k in mw)delete mw[k];fit();size();kick()});fit();
window.Tree={faithName,faiths,core,KD,parents,fams,shows,MB,GR,GN,PC,grade,get checked(){return CKD},isCk:k=>CKD.has(k),setCk,by,num,side,gen,kids,LN,MODES,branch,ev,NK,hue,setHue,tint,hid:HF_=>HF.has(HF_),hide:setHid,get hidden(){return[...HF]},set onhide(f){onhide=f},root:setRoot,get center(){return root},set onroot(f){onroot=f},select:(k,go)=>{sel=k;kick();if(k&&go!==false)setTimeout(()=>focus(k),20)},focus,whole:()=>fly(whole()),home:()=>fly(home()),zoom:k=>zoom(k,w/2,h/2,1),mode:m=>{mode=m;kick()},get now(){return mode},get cam(){return cam},cell,size,LVC};
})();
