import {THREE,Shot,hero,mask,glyph,sky,toon,flat,shaft,tex,seed,rnd,cl,lerp,sg,io,out} from '../kit.js';import {dawnField} from './bank.js';
const PI=Math.PI,night=[[0,'#080d33'],[.55,'#1d2b77'],[.85,'#4a4a9e'],[1,'#7a5a9a']];
// generic train, no brand shapes: long hull along z at x
function train(S,x,z0,n,c='#2c3f8f',lit='#ffc861'){const g=S.grp([x,0,z0]);for(let i=0;i<n;i++){const z=-i*9.2;const b=S.box(2.6,2.7,8.9,c,[0,2,z],[0,0,0],g);S.cyl(1.3,1.3,8.9,c,[0,3.3,z],[PI/2,0,0],g,24);S.box(2.64,.28,8.92,'#e3643a',[0,1.35,z],[0,0,0],g);S.box(2.2,.7,8.4,'#141a40',[0,.4,z],[0,0,0],g);
  for(let k=0;k<5;k++)for(const s of[-1,1]){S.box(.08,.95,1.05,flat(lit),[s*1.31,2.55,z-3.2+k*1.6],[0,0,0],g)}}return g}
const ticketTex=()=>tex(512,256,(x,w,h)=>{x.fillStyle='#fff0cd';x.fillRect(0,0,w,h);x.fillStyle='#e3643a';x.fillRect(0,0,w,44);x.fillStyle='#2a2450';for(let i=0;i<3;i++)x.fillRect(30,76+i*40,180-i*30,14);x.fillRect(300,80,150,90);x.fillStyle='#fff0cd';x.font='700 74px Anton';x.textAlign='center';x.fillText('SEAT',375,150);x.setLineDash([10,8]);x.strokeStyle='#2a2450';x.lineWidth=5;x.beginPath();x.moveTo(250,50);x.lineTo(250,h);x.stroke()});
const plat=(S,c='#4d4c9c',l='#ffc64f')=>{S.floor('#232356',120,120,-1);S.box(7,1,120,c,[0,-.5,-40]);S.box(.3,.03,120,flat(l),[1.9,.02,-40])};
const lamps=(S,n,x=-2.6,col='#ffb545')=>{for(let i=0;i<n;i++){const z=2-i*5.5;S.cyl(.07,.1,4.6,'#1b1c4a',[x,2.3,z],[0,0,0],null,10);S.box(1.1,.12,.12,'#1b1c4a',[x+.5,4.55,z]);S.add(new THREE.SphereGeometry(.24,16,12),flat('#ffe19a'),[x+1,4.35,z]);S.glow(col,3.6,[x+1,4.35,z],.75)}};
export default {
 window(){const S=new Shot({bg:'#121a4a',light:'#8ea4ff',shade:'#2b3a86',sunI:1.2,from:[-4,8,10],r:8,fov:34,cam:[[1.1,1.9,9.4],[-.5,1.9,8],[0,2.2,0],[0,2,0]]});
  S.box(16,1.9,.6,'#2f43a0',[0,-.15,0]);S.box(16,6,.6,'#2f43a0',[0,6.5,0]);for(const x of[-5,-2.15,2.15,5])S.box(1.1,3.1,.6,'#2f43a0',[x,2.2,0]);S.box(16,.32,.7,'#e3643a',[0,.45,0]);
  S.box(14,6,.2,flat('#ffb74a'),[0,2.2,-3.2]);S.glow('#ffdf9a',7,[0,3,-3],.6);S.pt('#ffc562',26,9,[.4,3.2,-.6]);
  for(const x of[-4.4,-1.05,1.75,4.6]){S.box(.95,2.3,.4,'#a13a4c',[x,1.5,-1.5],[0,0,.04]);S.box(.95,.5,.44,'#fff0cd',[x,2.45,-1.46],[0,0,.04])}
  const h=hero(S,[.35,.35,-.95],{ry:PI});S.fx.push(t=>h.step(t,0));
  const tag=S.box(.7,.42,.05,flat('#ff4a3a'),[-1.05,2.98,-1.1]);S.add(new THREE.PlaneGeometry(.62,.34),new THREE.MeshBasicMaterial({map:tex(248,136,(x,w,h)=>{x.fillStyle='#ff4a3a';x.fillRect(0,0,w,h);x.fillStyle='#fff4dc';x.font='92px Anton';x.textAlign='center';x.fillText('24A',w/2,104)})}),[-1.05,2.98,-1.06]);
  const m=mask(S,[-1.35,0,3.1],{ry:PI*.93});S.fx.push(lt=>{m.position.x=lerp(-2.4,-.95,out(lt/2.2))});return S},
 platform(){const S=new Shot({bg:sky(night,{stars:160,clouds:12,cloud:'#3a4bb0',cy:.36}),light:'#93a4ff',shade:'#30409a',sunI:1.3,from:[-8,12,8],r:18,at:[0,0,-6],fov:42,cam:[[-.6,1.6,9.5],[-.4,1.7,7.6],[.5,2.3,-8],[.5,2.3,-8]],fog:['#26348a',16,70]});
  plat(S);train(S,3.9,2,8);lamps(S,8);const h=hero(S,[-.3,0,2.4],{ry:PI});const b=S.box(.42,.55,.24,'#7a3524',[.12,.4,2.35]);S.fx.push(lt=>{h.step(lt,1);h.position.z=2.4-lt*.8;b.position.z=2.3-lt*.8});return S},
 intruder(){const S=new Shot({bg:sky([[0,'#1a0822'],[.7,'#5a1838'],[1,'#a83a34']],{}),light:'#ff5a3c',shade:'#54225c',from:[7,9,-9],r:14,at:[0,0,-2],fov:40,cam:[[-1.8,1.2,8],[-1.3,1.3,6.6],[.7,2.1,0],[.7,2.1,0]],fog:['#5a1838',14,46]});
  plat(S,'#6a3158','#ff7a4a');train(S,3.5,3,6,'#4a2350','#ff6a45');S.box(.12,2.5,1.7,flat('#ff5a35'),[2.16,1.9,.2]);S.glow('#ff3a20',7,[1.9,2,.2],.6);
  const m=mask(S,[-1,0,1],{});S.fx.push((lt,d)=>{const k=io(lt/d);m.position.set(lerp(-1.1,1.75,k),Math.abs(Math.sin(lt*5))*.05,.3);m.rotation.y=lerp(0,1.3,sg(lt,.2,.8))});return S},
 tickets(){const S=new Shot({bg:sky([[0,'#1a1450'],[.5,'#6a3a80'],[.8,'#e0705a'],[1,'#ffb35a']],{stars:60,clouds:26,cloud:'#ff9a7a',cy:.5}),light:'#ffc470',shade:'#6a4590',from:[5,8,8],r:14,fov:44,cam:[[0,1,8],[0,2.4,8.6],[0,3.2,0],[0,4.4,0]],inkFar:90});S.inkFar=80;
  const map=ticketTex(),mm=toon('#ffffff',{map});seed(8);const g=new THREE.PlaneGeometry(1.15,.58,6,1);const n=90,m=S.inst(g,mm,n);const q=[...Array(n)].map(()=>[rnd(),rnd()*6.28,1+rnd()*5,rnd(),.55+rnd()*.7]);
  S.fx.push(lt=>{q.forEach((e,i)=>{const u=(e[0]+lt*.075)%1,a=e[1]+u*4.4,r=.6+u*e[2];m.put(i,[Math.cos(a)*r,-1.6+u*11,Math.sin(a)*r-2],[Math.sin(lt*2.2+e[1])*.7,-a+PI/2,Math.sin(lt*3+e[1]*3)*.5],e[4])});m.instanceMatrix.needsUpdate=true});
  const h=hero(S,[0,-1.3,1.2],{ry:PI,arm:1});h.arm.rotation.x=-1.15;S.floor('#5a3a7a',60,60,-1.3);S.fx.push(t=>h.step(t,0));return S},
 chest(){const S=new Shot({bg:'#0a2630',light:'#9ffbe0',shade:'#1e5a6a',from:[-3,11,5],r:9,fov:38,cam:[[1.8,1.8,11.5],[-.3,1.9,10],[0,2,0],[0,2,0]],fog:['#0d3540',10,26]});
  S.floor('#2f8a8c');const w=toon('#ffffff',{map:glyph('#2a7a80','#195560',2,2,8)});S.box(16,10,.5,w,[0,5,-4.5]);S.box(.5,10,12,w,[-4,5,0]);S.box(.5,10,12,w,[4,5,0]);S.box(3,.45,2.4,'#174a55',[0,.22,0]);
  S.box(2.3,1.25,1.4,'#d99a3a',[0,1.05,0]);S.cyl(.7,.7,2.3,'#e9b04c',[0,1.68,0],[0,0,PI/2],null,24);for(const x of[-.85,.85]){S.box(.2,1.3,1.46,'#7a3f22',[x,1.05,0]);S.cyl(.74,.74,.2,'#7a3f22',[x,1.68,0],[0,0,PI/2],null,24)}
  S.box(.55,.62,.16,'#5ff0c8',[0,1.45,.78]);S.add(new THREE.TorusGeometry(.2,.055,10,24,PI),'#e8fff6',[0,1.76,.78]);S.box(.09,.2,.05,'#0a2630',[0,1.42,.88]);S.glow('#4affc8',4.6,[0,1.5,1.1],.42);
  shaft(S,[-.7,5.5,-.6],[0,0,-.12],3,11,'#7fffe0',.16);S.dust(60,'#c8fff0',[-3,0,-3,3,6,3],.04);return S},
 conductor(){const S=new Shot({bg:'#1c0716',light:'#ff6a3f',shade:'#4c1c4a',from:[4,10,-7],r:10,at:[0,0,0],fov:38,cam:[[.6,1.6,9.6],[.1,1.6,8.3],[.05,1.8,0],[.05,1.8,0]],fog:['#48122c',9,24]});
  const c=toon('#6a2440');S.floor('#8a2f3f');for(let i=0;i<7;i++)for(const s of[-1,1]){S.box(.3,4.2,.3,c,[s*2.2,2.1,2-i*2]);S.box(.12,1.3,1.4,flat('#ff7a48'),[s*2.3,2.4,1-i*2]);S.box(1.2,1.5,.35,'#a13a4c',[s*1.65,.75,.6-i*2])}S.box(4.8,.3,16,c,[0,4.2,-4]);S.glow('#ff3a20',9,[0,2.4,-9],.8);S.pt('#ff9a60',9,6,[0,2.6,2.2]);
  const m=mask(S,[0,0,-1.2],{});S.cyl(.3,.27,.2,'#2b3f9f',[0,2.36,.05],[.1,0,0],m,20);S.cyl(.38,.38,.04,'#141a40',[0,2.26,.14],[.1,0,0],m,20);const a=S.cyl(.07,.1,.9,'#17101f',[.38,1.25,.5],[PI/2.1,0,-.2],m,12);
  const tk=S.add(new THREE.PlaneGeometry(.8,.4),new THREE.MeshBasicMaterial({map:ticketTex(),side:2}),[.42,1.35,1.05],[0,0,.1],1,m);S.glow('#ffd27a',1.9,[.42,1.35,1.1],.55,m);S.fx.push(lt=>{m.position.z=-1.6+out(lt/2.5)*.9;tk.rotation.z=.1+Math.sin(lt*2)*.06});
  const h=hero(S,[-.55,0,2.7],{ry:PI});S.fx.push(t=>h.step(t,0));return S},
 sunrise(){const S=new Shot({bg:sky([[0,'#5a90a8'],[.35,'#f0a184'],[.55,'#ffd48a'],[1,'#ffe6ab']],{clouds:20,cloud:'#ff9a86',cy:.16,sun:[.42,.5,52,'#fff6d0']}),light:'#ffd98a',shade:'#7a5a78',from:[-3,7,-14],r:20,fov:42,cam:[[-.8,1.6,8.4],[-.6,1.8,9.4],[-.3,2.1,-8],[-.3,2.2,-8]],fog:['#ffcf90',18,80],ink:'#4a2430'});
  plat(S,'#d99a62','#fff0b8');const tr=train(S,3.9,0,7,'#5a86a8','#fff0c0');for(let i=0;i<8;i++){const z=1-i*5.5;S.cyl(.07,.1,4.6,'#6a4058',[-2.6,2.3,z],[0,0,0],null,10);S.box(1.1,.12,.12,'#6a4058',[-2.1,4.55,z])}
  const h=hero(S,[-.35,0,2.8],{ry:PI});const p=S.box(.2,.36,.03,flat('#7dffd8'),[-.02,1.05,2.3]);S.glow('#4affc8',1.3,[-.02,1.05,2.3],.7);S.fx.push(lt=>{h.step(lt,1);h.position.z=2.8-lt*.35;tr.position.z=-lt*2.2});S.dust(40,'#fff2c0',[-3,0,-6,3,5,4]);return S},
 outro(){return dawnField(true)}
};
