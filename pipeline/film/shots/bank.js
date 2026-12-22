import {THREE,Shot,hero,guardian,mask,glyph,sky,toon,flat,shaft,seed,rnd,cl,lerp,sg,io,out,coinGeo} from '../kit.js';
const PI=Math.PI,gold='#ffb931';
const hall=(S,c1,c2,n=6,w=5.2,gap=6)=>{const m=toon('#ffffff',{map:glyph(c1,c2,1,3,4)}),d=toon(c2);for(let i=0;i<n;i++)for(const s of[-1,1]){S.box(1.9,16,1.9,m,[s*w,8,-i*gap]);S.box(2.6,.8,2.6,d,[s*w,.4,-i*gap]);S.box(2.6,.8,2.6,d,[s*w,15.4,-i*gap])}};
const coins=(S,n,f,sc=1)=>{seed(31);const m=S.inst(coinGeo(),gold,n);const q=[...Array(n)].map(()=>[rnd(),rnd(),rnd(),rnd()]);S.fx.push((lt,d,k)=>{q.forEach((e,i)=>{const [p,r]=f(e,lt,d,k,i);m.put(i,p,r,sc)});m.instanceMatrix.needsUpdate=true});return m};
export default {
 vault(){const S=new Shot({bg:'#2a1240',light:'#ffb545',shade:'#7a3b52',from:[-7,13,9],at:[0,2,-6],r:16,fov:42,cam:[[0,1.7,14],[0,2,11.6],[0,4.9,-8],[0,4.7,-8]],fog:['#5a2440',18,60]});
  S.floor(toon('#ffffff',{map:glyph('#c9742c','#9c4d22',10,10,8)}));S.box(30,24,1,toon('#ffffff',{map:glyph('#e2952f','#b8641d',3,2.4,2)}),[0,12,-10]);
  S.cyl(4.7,4.7,.7,'#2b2250',[0,5.4,-9.5],[PI/2,0,0],null,48);S.cyl(3.9,3.9,.3,flat('#ffe38a'),[0,5.4,-9.1],[PI/2,0,0],null,48);S.glow('#ffb63a',19,[0,5.4,-8.4],.75);
  const d=S.grp([-4.2,5.4,-8.8],[0,-1.25,0]);const dm=toon('#d98a2b');S.cyl(4,4,.9,dm,[4,0,0],[PI/2,0,0],d,48);S.cyl(3.1,3.1,1.1,'#7a3a20',[4,0,0],[PI/2,0,0],d,40);S.cyl(1,1,1.6,'#f2b344',[4,0,0],[PI/2,0,0],d,24);for(let i=0;i<6;i++)S.cyl(.14,.14,3.6,'#f2b344',[4,0,.8],[0,0,i*PI/6*2],d,10);
  coins(S,420,(e,lt)=>{const u=(e[0]+lt*.16)%1,z=lerp(-9,9,u),x=Math.sin(u*5+1)*1.6*u+(e[1]-.5)*(1.6+u*3.4);return [[x,u<.12?lerp(2.4,.2,out(u/.12))+e[2]*.3:.06+e[2]*.35,z],[e[2]*3+lt*2*(u<.12),e[3]*6,e[1]*2]]},1.35);
  const h=hero(S,[.2,.35,4.6],{ry:PI});S.fx.push(t=>h.step(t,0));S.dust(50,'#ffe2a0',[-6,0,-8,6,9,4]);return S},
 facade(){const S=new Shot({bg:sky([[0,'#0d1140'],[.55,'#2b2a72'],[.8,'#7a3f7d'],[1,'#c0603f']],{stars:120,clouds:16,cloud:'#5a4a9c',cy:.34}),light:'#8fa2ff',shade:'#3a3f8f',sunI:1.5,from:[-9,14,8],r:18,fov:40,cam:[[1.2,1.3,15],[.4,1.5,13],[0,4.6,-6],[0,4.4,-6]],fog:['#2b2a72',22,70]});
  S.floor('#4a4794');const st=toon('#8a82cf');for(let i=0;i<9;i++)S.box(17-i*.5,.3,1,st,[0,.15+i*.3,-1.4-i*.55]);S.box(17,2.7,14,st,[0,1.35,-13]);const m=toon('#ffffff',{map:glyph('#a79be0','#6d62b4',.6,2,6)});
  for(let i=0;i<6;i++){S.cyl(.62,.72,8,m,[-6.5+i*2.6,6.7,-7.4],[0,0,0],null,16);S.box(1.7,.5,1.7,st,[-6.5+i*2.6,10.8,-7.4])}S.box(17,1.6,5,m,[0,11.8,-9]);const tri=new THREE.Shape([[-8.8,0],[8.8,0],[0,3.6]].map(a=>new THREE.Vector2(...a)));S.add(new THREE.ExtrudeGeometry(tri,{depth:4,bevelEnabled:false}),m,[0,12.6,-11]);
  S.box(17,8,.5,'#3a3580',[0,6.7,-10]);S.box(3.1,6.6,.6,flat('#ffb640'),[0,6,-9.7]);S.glow('#ff9d2e',13,[0,5.8,-9],.7);S.pt('#ffae3d',40,14,[0,5,-7.5]);
  const h=hero(S,[0,0,5],{ry:PI});S.fx.push((lt,d,k)=>{h.step(lt,1);h.position.z=5-lt*.9});return S},
 maker(){return guard(-1)},checker(){return guard(1)},
 pass(){const S=new Shot({bg:'#1c0a1f',light:'#ff4a30',shade:'#4a1f55',from:[0,9,-12],at:[0,0,4],r:14,fov:42,cam:[[0,1.2,13.5],[0,1.2,12.2],[0,3.6,0],[0,3.4,0]],fog:['#3a1030',16,46]});
  S.floor(toon('#ffffff',{map:glyph('#8a3a4a','#5a2038',9,9,8)}));const mp=glyph('#d98a4a','#8a4426',1,1,5);const a=guardian(S,[-2.75,0,-1],.35,{map:mp,stone:'#ffffff'}),b=guardian(S,[2.75,0,-1],-.35,{map:mp,stone:'#ffffff'});
  S.box(24,20,1,'#5a1c38',[0,10,-9]);S.box(2.9,9,.4,flat('#ff5a35'),[0,4.5,-8.4]);S.glow('#ff3a20',14,[0,5,-8],.6);
  const m=mask(S,[0,0,-5],{});S.fx.push((lt,d)=>{const k=io(sg(lt,0,d*.95));m.position.z=lerp(-5,2.6,k);m.position.y=Math.abs(Math.sin(lt*5))*.05;const z=io(sg(lt,d*.35,d*.6));[a,b].forEach(g=>{g.head.rotation.x=z*.55;g.setC(z>.4?'#ff2f22':'#ffd982');g.lg.material.opacity=z>.4?.45:.8})});return S},
 river(){const S=new Shot({bg:'#141044',light:'#ffbe55',shade:'#3b2f86',from:[-10,16,4],at:[0,0,-16],r:30,fov:44,cam:[[0,13,12],[0,17,6],[0,0,-14],[0,0,-18]],fog:['#241a5e',30,80]});
  S.floor('#5148a6',120,120);const N=19,dm=toon('#ffffff',{map:glyph('#8a7bdc','#5a4bb0',1,1,3)}),L=flat('#ffd26a'),ds=[];
  for(let i=0;i<57;i++){const r=Math.floor(i/N),a=lerp(-1.25,1.25,(i%N)/(N-1)),R=13+r*7;const x=Math.sin(a)*R,z=-6-Math.cos(a)*R;ds.push([x,z]);const g=S.grp([x,0,z],[0,-a*1,0]);S.box(1.5,2.7,.9,dm,[0,1.35,0],[0,0,0],g);S.box(.85,1.8,.2,L,[0,.95,.45],[0,0,0],g)}
  coins(S,900,(e,lt,d,k,i)=>{const [x,z]=ds[i%57],u=(e[0]+lt*.3)%1,q=io(u);const X=x*q*q*.4+x*q*.6;return [[X+(e[1]-.5)*.7,.1+Math.sin(u*PI)*.25+e[2]*.15,lerp(5,z+.6,q)+(e[2]-.5)*.5],[e[2],e[3]*6,0]]},1.7);return S},
 frozen(){const S=new Shot({bg:sky([[0,'#071a3d'],[1,'#1c4a78']]),light:'#d5f3ff',shade:'#2a5c9a',from:[6,12,6],r:10,fov:38,cam:[[2.4,1.7,10],[-.6,1.6,8.8],[0,1.7,0],[0,1.7,0]],fog:['#123a66',12,34]});
  S.floor('#5fa3cf');seed(4);const ic=toon('#a9e2f6',{transparent:true,opacity:.62});for(let i=0;i<15;i++){const a=rnd()*6.3,r=rnd()*2.4,h=1.2+rnd()*3*(1-r/3);S.add(new THREE.CylinderGeometry(.08,.62,h,6),ic,[Math.cos(a)*r,h/2,Math.sin(a)*r-.6],[(rnd()-.5)*.5,rnd()*3,(rnd()-.5)*.5])}
  coins(S,170,(e)=>[[Math.cos(e[0]*6.3)*e[1]*1.9,e[2]*2.4*(1-e[1]*.6)+.1,Math.sin(e[0]*6.3)*e[1]*1.9-.4],[e[2]*6,e[3]*6,0]],1.3);
  const st=toon('#3c6fa8');for(let i=0;i<9;i++)S.box(1.2,9,1.2,st,[-9+i*2.25,4.5,-9]);S.dust(90,'#ffffff',[-4,0,-4,4,7,5],.04);return S},
 lantern(){const S=new Shot({bg:sky([[0,'#0b1238'],[1,'#28407e']],{stars:140}),light:'#7f97ff',shade:'#33407f',sunI:1.1,from:[-6,12,4],r:14,fov:38,cam:[[0,1.3,9],[0,1.4,7.4],[0,2,-4],[0,2,-4]],fog:['#1c2c66',12,40]});
  S.floor('#424f96');const m=toon('#ffffff',{map:glyph('#6b78c4','#434f97',1,2,9)});for(let i=0;i<7;i++)for(const s of[-1,1]){S.box(2.6,6+((i*7)%4),3,m,[s*4.6,3.4,-i*3.6]);S.box(.7,1.1,.1,flat(i%3?'#2a3475':'#ffc65a'),[s*3.6,2+(i%2),-i*3.6+1.52])}
  [[-.95,1.6],[.95,1.2],[0,-.4]].forEach(([x,z],i)=>{const h=hero(S,[x,0,z],{ry:PI,cloth:'#5a74c9',sash:'#cfd9ff'});const l=S.grp([x+.42,.95,z-.3]);S.box(.16,.24,.16,flat('#ffd675'),[0,0,0],[0,0,0],l);S.glow('#ffb03a',2.6,[0,0,0],.9,l);S.pt('#ffb03a',7,5,[0,0,0],l);S.fx.push(lt=>{h.step(lt+i*.4,1);h.position.z=z-lt*.7;l.position.z=z-.3-lt*.7;l.position.x=x+.42+Math.sin(lt*3+i)*.05})});return S},
 dawn(){const S=dawnField();return S},
 outro(){return dawnField(true)}
};
function guard(s){const S=new Shot({bg:'#3a1a3c',light:'#ffbf52',shade:'#7d3f58',from:[-s*7,11,9],at:[0,3,0],r:13,fov:44,cam:[[s*3.2,1.2,12.6],[s*1.8,1.3,11.4],[0,3.3,0],[0,3.4,0]],fog:['#6a2f45',14,40]});
 S.floor(toon('#ffffff',{map:glyph('#cf7f35','#9c5426',10,10,8)}));const wall=S.box(34,24,1,toon('#ffffff',{map:glyph(s<0?'#e39a34':'#d9803a',s<0?'#b4661f':'#a34f22',3.4,2.4,s<0?2:12)}),[0,12,-5]);const g=guardian(S,[0,0,-1],s*.18,{map:glyph('#cf8a3f','#8a4c22',1,1,5),stone:'#ffffff',dark:s<0?'#26306e':'#6e2440'});
 const h=hero(S,[s*.05,0,5.2],{ry:PI,arm:1});h.arm.rotation.x=-.5;const p=S.box(.26,.36,.02,flat('#fff6da'),[s*.05-.2,1.72,4.65]);S.fx.push((lt,d)=>{h.step(lt,0);g.lg.material.opacity=.6+.25*Math.sin(lt*4)});S.dust(40,'#ffe2a0',[-4,0,-3,4,8,5]);return S}
export function dawnField(end){const S=new Shot({bg:sky([[0,'#6fa0a8'],[.3,'#f2a27d'],[.52,'#ffcf83'],[.6,'#ffe3a0'],[1,'#e8a04a']],{clouds:22,cloud:'#ff9a86',cy:.12,sun:[.5,.5,46,'#fff3c4']}),light:'#ffdf8a',shade:'#8a5a4a',from:[1.5,9,-16],r:20,fov:38,cam:end?[[0,2.6,13],[0,3.4,14],[0,2.6,-10],[0,3,-10]]:[[0,1.5,6.8],[0,1.7,7.8],[0,2,-10],[0,2.1,-10]],fog:['#f4b566',16,70],ink:'#4a2418'});
 S.floor('#c98a35',200,200);seed(12);const n=2600,g=new THREE.ConeGeometry(.035,1,3);g.translate(0,.5,0);const m=S.inst(g,toon('#f0b548'),n,false);const q=[...Array(n)].map(()=>{const z=7-Math.pow(rnd(),1.6)*40;return [(rnd()-.5)*(9+(7-z)*.9),z,.5+rnd()*.7,rnd()*6]}).filter(e=>!(Math.abs(e[0])<.55&&e[1]>.6));m.count=q.length;
 S.fx.push((lt,d,k,t)=>{q.forEach((e,i)=>m.put(i,[e[0],0,e[1]],[.1,0,Math.sin(t*1.6+e[0]*.6+e[1]*.3)*.22],e[2]*1.15));m.instanceMatrix.needsUpdate=true});
 const h=hero(S,[0,0,end?-1:.4],{ry:PI});S.fx.push((lt,d)=>{h.step(lt,1);h.position.z=(end?-1:.4)-lt*.45});S.dust(60,'#fff2c0',[-5,.3,-8,5,6,5],.035);return S}
