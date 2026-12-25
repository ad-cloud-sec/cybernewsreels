// Cyber 101 #9, the CIA triad, storybook theme. One bakery, one secret recipe, one burglar. Stills for a 4:5 carousel.
import {human,thief,person,lock,check,rbox,PI} from '../kit2.js';
import {THREE,Shot,sky,toon,flat,tex,seed,rnd,cl,lerp} from '../kit.js';
const rr=(a,b)=>lerp(a,b,rnd());
const brick=(a,b,rx,ry)=>tex(512,512,(x,w,h)=>{x.fillStyle=b;x.fillRect(0,0,w,h);seed(9);for(let r=0;r<10;r++)for(let c=-1;c<6;c++){x.globalAlpha=.7+rnd()*.3;x.fillStyle=a;x.beginPath();x.roundRect(c*102+(r%2)*51+4,r*51.2+4,94,43,7);x.fill()}x.globalAlpha=1},rx,ry);
const planks=(a,b,rx,ry)=>tex(512,512,(x,w,h)=>{x.fillStyle=a;x.fillRect(0,0,w,h);seed(3);for(let i=0;i<8;i++){x.fillStyle=i%2?'#ffffff14':'#00000016';x.fillRect(i*64,0,64,h);x.strokeStyle=b;x.lineWidth=5;x.beginPath();x.moveTo(i*64,0);x.lineTo(i*64,h);x.stroke()}},rx,ry);
const cobble=()=>tex(512,512,(x,w,h)=>{x.fillStyle='#6d5a86';x.fillRect(0,0,w,h);seed(4);for(let r=0;r<8;r++)for(let c=-1;c<9;c++){x.fillStyle=['#b9a0b4','#a78fae','#c9b0b4','#9a86aa'][Math.floor(rnd()*4)];x.beginPath();x.roundRect(c*64+(r%2)*32+4,r*64+4,56,56,20);x.fill()}},7,7);
const text=(s,o={})=>tex(o.w||1024,o.h||256,(x,w,h)=>{if(o.bg){x.fillStyle=o.bg;x.fillRect(0,0,w,h)}x.fillStyle=x.strokeStyle=o.c||'#ffe3a0';if(o.fr){x.lineWidth=12;x.strokeRect(18,18,w-36,h-36)}x.textAlign='center';x.textBaseline='middle';s.split('|').forEach((l,i,a)=>{x.font=`400 ${o.px||150}px LilitaOne`;x.fillText(l,w/2,h/2+(i-(a.length-1)/2)*(o.lh||(o.px||150)*1.05)+8)})});
const pic=(S,t,w,h,p,r=[0,0,0],par,tr)=>S.add(new THREE.PlaneGeometry(w,h),flat('#ffffff',tr?{map:t,transparent:true}:{map:t,transparent:true,opacity:.5,blending:THREE.NoBlending}),p,r,1,par); // alpha .5 = lettering, the storybook filter keeps it sharp
// face: brows and mouth. mood: happy, smug, shock, worry
function face(S,g,mood){const h=g.head,d=flat('#2a1420'),R=.215;
 if(mood==='happy'||mood==='smug')S.add(new THREE.TorusGeometry(mood==='smug'?.05:.065,.014,8,18,PI),d,[mood==='smug'?.03:0,-.055,R-.012],[0,0,PI+(mood==='smug'?.35:0)],1,h);
 if(mood==='shock')S.add(new THREE.SphereGeometry(.05,14,12),d,[0,-.095,R-.025],[0,0,0],[.85,1.2,.4],h);
 if(mood==='worry')S.add(new THREE.TorusGeometry(.05,.013,8,18,PI),d,[0,-.12,R-.018],[0,0,0],1,h);
 if(g.crook)return;const t={happy:0,smug:-.35,shock:.3,worry:.4}[mood];for(const s of[-1,1])S.box(.085,.02,.02,d,[s*.078,mood==='shock'?.115:.095,.2],[0,0,-s*t],h);
 if(mood==='happy')for(const s of[-1,1])S.add(new THREE.SphereGeometry(.035,10,8),flat('#f08a70'),[s*.13,-.05,.165],[0,0,0],[1,.7,.4],h)}
function baker(S,p,o={}){const g=human(S,p,{cloth:'#fff4e2',legs:'#3a4a86',skin:'#c98a5c',hair:'#4a2418',shoe:'#6a3420',scarf:'#e23b3b',...o});
 const h=g.head;S.cyl(.215,.205,.2,'#fffaf0',[0,.2,-.01],[-.08,0,0],h,24);for(const [x,y,z,r] of[[0,.4,-.02,.2],[-.15,.36,.02,.15],[.15,.36,.02,.15],[0,.36,.13,.14],[0,.36,-.15,.14]])S.add(new THREE.SphereGeometry(r,18,14),'#fffaf0',[x,y,z],[0,0,0],1,h);
 S.add(rbox(.36,.62,.05,.07),'#e8603a',[0,.98,.2],[.03,0,0],1,g);S.add(rbox(.2,.13,.04,.03),'#ffc23c',[0,.9,.235],[0,0,0],1,g);
 face(S,g,o.mood||'happy');return g}
const crook=(S,p,o={})=>{const g=thief(S,p,o);g.crook=1;face(S,g,o.mood||'smug');return g};
const arm=(g,i,x,z=0)=>{g.arms[i].rotation.x=x;g.arms[i].rotation.z=z};
// the secret recipe: fat red book, gold clasp, chef hat on the cover
function book(S,p,sc=1,r=[0,0,0],par){const g=new THREE.Group();g.position.set(...p);g.rotation.set(...r);g.scale.setScalar(sc);(par||S.s).add(g);
 S.add(rbox(1,1.3,.3,.06),'#c4262e',[0,0,0],[0,0,0],1,g);S.box(.95,1.22,.22,'#fff0cc',[.05,0,0],[0,0,0],g);S.box(.14,1.32,.33,'#8a1722',[-.46,0,0],[0,0,0],g);
 pic(S,text('SECRET|RECIPE',{w:512,h:640,px:126,lh:160,bg:'#d42f36',fr:1,c:'#ffd66e'}),.84,1.12,[.05,0,.165],[0,0,0],g);
 for(const y of[-.6,.6])for(const x of[-.44,.48])S.box(.13,.13,.35,'#ffc23c',[x,y,0],[0,0,0],g);return g}
const cake=(S,p,sc,c='#ffb3b8',par)=>{const g=new THREE.Group();g.position.set(...p);g.scale.setScalar(sc);(par||S.s).add(g);S.cyl(.62,.62,.07,'#fff6ea',[0,.03,0],[0,0,0],g,30);[[.5,.34,.24],[.36,.3,.56]].forEach(([r,h,y])=>{S.cyl(r,r,h,'#c98548',[0,y,0],[0,0,0],g,30);S.cyl(r+.03,r+.03,.12,c,[0,y+h/2,0],[0,0,0],g,30);for(let i=0;i<10;i++){const a=i*.628;S.add(new THREE.SphereGeometry(.07,10,8),c,[Math.cos(a)*r,y+h/2-.09-(i%3)*.03,Math.sin(a)*r],[0,0,0],[1,1.5,1],g)}});S.add(new THREE.SphereGeometry(.09,14,12),'#d8262f',[0,.86,0],[0,0,0],1,g);return g};
const loaf=(S,p,r=0,sc=1,par)=>{const g=new THREE.Group();g.position.set(...p);g.rotation.y=r;g.scale.setScalar(sc);(par||S.s).add(g);S.add(new THREE.CapsuleGeometry(.13,.36,8,16),'#d8924a',[0,0,0],[0,0,PI/2],1,g);for(const x of[-.14,0,.14])S.box(.035,.03,.17,'#ffe0a0',[x,.12,0],[0,.5,0],g);return g};
function lamp(S,p){S.cyl(.05,.09,2.9,'#2c2450',[p[0],1.45,p[2]]);S.box(.34,.46,.34,flat('#ffd98a'),[p[0],3.1,p[2]]);S.add(new THREE.ConeGeometry(.34,.3,4),'#2c2450',[p[0],3.48,p[2]],[0,PI/4,0]);S.glow('#ffb040',2.8,[p[0],3.1,p[2]+.2],.6)}
const dusk=o=>new Shot({bg:sky([[0,'#232a78'],[.3,'#6a48a8'],[.52,'#e87a94'],[.7,'#ffb880'],[1,'#ffe0a8']],{stars:90,clouds:24,cloud:'#ff9aa4',cy:.25}),light:'#ffc284',shade:'#6a62b8',ambI:3.3,fov:42,from:[-6,9,10],r:13,fog:['#d08ab0',22,80],ink:'#1c0f2c',...o});
// shop front: door in the middle, two bright windows full of bread
function shop(S,o={}){const W=brick('#c8603e','#7c3140',2.4,2.3);S.floor(toon('#ffffff',{map:cobble()}),60,40);S.box(9.4,.18,2.2,'#d8c0b8',[0,.09,-.7]);
 S.box(8.4,8.4,2,toon('#ffffff',{map:W}),[0,4.2,-2.6]);
 const warm=flat('#ffdf92');for(const s of[-1,1]){S.box(2.35,2.1,.12,'#5a2c20',[s*2.35,1.75,-1.58]);S.box(2.1,1.85,.1,warm,[s*2.35,1.75,-1.54]);S.box(2.5,.16,.5,'#7a3f26',[s*2.35,.68,-1.4]);S.box(.07,1.85,.12,'#5a2c20',[s*2.35,1.75,-1.5]);S.box(2.1,.07,.3,'#7a3f26',[s*2.35,1.72,-1.45]);
  for(let i=0;i<3;i++){loaf(S,[s*2.35-.68+i*.68,.92,-1.36],.2*i,1);loaf(S,[s*2.35-.68+i*.68,1.88,-1.36],-.2*i,.9)}S.glow('#ffb850',4.2,[s*2.35,1.7,-1.2],.32)}
 S.box(1.75,2.75,.14,'#5a2c20',[0,1.4,-1.58]);S.box(1.45,2.5,.12,o.shut?'#7a3f26':warm,[0,1.35,-1.52]);if(!o.shut){for(const x of[0])S.box(.07,2.5,.13,'#5a2c20',[x,1.35,-1.5]);S.glow('#ffc050',4,[0,1.4,-1.1],.4)}
 const n=14;for(let i=0;i<n;i++){const c=i%2?'#fff4e2':'#d8363a',x=(i-(n-1)/2)*.56;S.box(.56,.07,1.25,c,[x,3.1,-1.05],[.42,0,0]);S.cyl(.28,.28,.07,c,[x,2.83,-.47],[PI/2-.1,0,0],undefined,20)}
 if(o.sign!==0){S.box(5.2,.95,.2,'#4a2418',[0,4.15,-1.5]);pic(S,text(o.sign||'THE BAKERY',{bg:'#6a3420',fr:1,h:190,px:128}),5,.8,[0,4.15,-1.38])}
 for(const s of[-1,1]){S.cyl(.32,.24,.5,'#c8602a',[s*1.2,.43,-1.05]);S.add(new THREE.SphereGeometry(.42,14,12),'#2f8f6a',[s*1.2,.95,-1.05]);seed(6+s);for(let i=0;i<7;i++)S.add(new THREE.SphereGeometry(.07,8,8),'#ff8a9a',[s*1.2+rr(-.35,.35),.95+rr(-.2,.35),-.72])}
 for(const s of[-1,1]){S.box(4,6.6,3,s<0?'#6a72c0':'#3f9a92',[s*6.4,3.3,-3.6]);for(let i=0;i<2;i++)for(let j=0;j<2;j++)S.box(.7,.9,.08,flat('#ffd98a'),[s*5.4+s*i*1.1,2+j*1.9,-2.06])}}
// warm kitchen
const roomShot=o=>new Shot({bg:'#3a2450',light:'#ffd08a',shade:'#7a5a9c',ambI:3.2,fov:42,from:[-4,9,9],r:12,fog:['#5a3462',18,46],ink:'#1c0f2c',...o});
function kitchen(S,o={}){S.add(new THREE.PlaneGeometry(24,18),toon('#ffffff',{map:planks('#b8703e','#6a3420',4,3)}),[0,0,3],[-PI/2,0,0]);S.add(new THREE.PlaneGeometry(24,14),toon('#ffffff',{map:brick(o.a||'#e0a070',o.b||'#a8604c',4,2.4)}),[0,7,-3.4]);S.box(24,.9,.12,'#8a4a3a',[0,.45,-3.3]);
 for(const [x,y,w] of o.sh||[]){S.box(w,.12,.6,'#7a3f26',[x,y,-3.05]);seed(Math.round(30+x*5+y*3));for(let X=x-w/2+.25;X<x+w/2-.15;X+=.46){const k=rnd();if(k<.4)loaf(S,[X,y+.2,-3],.3,.85);else{const c=['#e8503a','#ffc23c','#2f9a92','#7a6ad0'][Math.floor(rnd()*4)];S.cyl(.15,.15,.38,c,[X,y+.25,-3]);S.cyl(.16,.16,.08,'#fff0d8',[X,y+.47,-3])}}}
 for(const [x,y] of o.la||[]){S.cyl(.02,.02,5,'#2a1c30',[x,y+2.8,-.8],[0,0,0],undefined,6);S.add(new THREE.ConeGeometry(.42,.36,22,1,true),'#e8503a',[x,y+.2,-.8]);S.add(new THREE.SphereGeometry(.16,14,12),flat('#ffe6a0'),[x,y,-.8]);S.glow('#ffb040',3.2,[x,y,-.6],.55)}}
function key(S,p,sc,r,par){const g=new THREE.Group();g.position.set(...p);g.rotation.set(...r);g.scale.setScalar(sc);(par||S.s).add(g);S.add(new THREE.TorusGeometry(.24,.075,12,26),'#ffc23c',[0,.62,0],[0,0,0],1,g);S.cyl(.07,.07,1.05,'#ffc23c',[0,-.1,0],[0,0,0],g,14);S.box(.28,.13,.12,'#ffc23c',[.16,-.5,0],[0,0,0],g);S.box(.2,.13,.12,'#ffc23c',[.13,-.28,0],[0,0,0],g);return g}
export {rr,brick,planks,cobble,text,pic,face,baker,crook,arm,book,cake,loaf,lamp,dusk,shop,roomShot,kitchen,key};
export default {
 cover(){const S=dusk({cam:[[.1,2.6,12.9],[.1,2.6,12.9],[0,2.1,0],[0,2.1,0]]});shop(S,{sign:0});
  const b=baker(S,[.25,.02,1.7],{ry:-.05,sc:1.12});arm(b,0,-1.05,.42);arm(b,1,-1.05,-.42);book(S,[.25,1.02,2.32],.72,[-.08,-.05,-.04]);S.glow('#ffd060',3.4,[.25,1.1,1.9],.5);
  const t=crook(S,[-1.85,0,.5],{ry:.62,sc:1.12});t.rotation.z=-.16;arm(t,1,-1.5,.1);
  person(S,[2.0,0,1.0],{ry:-.55,sc:1.06,style:'long',skin:'#8a5432',cloth:'#2f9a92',skirt:'#5a3f8a',bag:'#ffc23c'});S.dust(46,'#ffe2a0',[-4,.4,-1,4,4.5,4],.05);return S},
 secret(){const S=roomShot({cam:[[.1,2.6,12.9],[.1,2.6,12.9],[0,2.1,0],[0,2.1,0]]});kitchen(S,{sh:[[2.6,3.1,1.9]],la:[[.4,4.1]]});
  // night window with the burglar outside
  S.box(1.95,2.35,.2,'#5a2c20',[-1.95,2.35,-3.25]);S.box(1.65,2.05,.1,flat('#5a78e0'),[-1.95,2.35,-3.16]);S.add(new THREE.SphereGeometry(.16,16,12),flat('#fff2c0'),[-2.62,3.12,-3.1],[0,0,0],[1,1,.2]);
  const t=crook(S,[-2.12,.72,-2.85],{sc:1.08,ry:.25,mood:'worry'});for(const q of [t.children[0],t.children[1]])q.visible=false;arm(t,0,-1.3,.1);arm(t,1,-1.3,-.1);S.box(2.1,1.5,.5,toon('#ffffff',{map:brick('#e0a070','#a8604c',.5,.5)}),[-1.95,.58,-2.62]);S.box(2.2,.16,.7,'#7a3f26',[-1.95,1.36,-2.6]);
  for(const s of[-1,1])S.box(.14,2.2,.34,'#5a2c20',[-1.95+s*.92,2.4,-2.55]);S.box(2,.14,.34,'#5a2c20',[-1.95,3.46,-2.55]);
  // the vault
  const g=S.grp([.95,0,-.6],[0,-.12,0]),st='#4a5aa8',d='#2c3676';S.box(2.5,2.65,.2,d,[0,1.55,-.75],[0,0,0],g);for(const s of[-1,1]){S.box(.42,2.65,1.6,st,[s*1.05,1.55,0],[0,0,0],g);S.box(.5,.24,.6,d,[s*.8,.12,.3],[0,0,0],g)}S.box(2.5,.42,1.6,st,[0,2.7,0],[0,0,0],g);S.box(2.5,.42,1.6,st,[0,.42,0],[0,0,0],g);S.box(1.7,1.9,.05,flat('#ffcf6a'),[0,1.55,-.6],[0,0,0],g);
  book(S,[0,1.52,-.05],1.1,[0,0,0],g);S.glow('#ffd060',3.6,[0,1.55,.1],.5,g);for(let i=0;i<5;i++)S.cyl(.055,.055,1.9,'#e8ecff',[-.68+i*.34,1.56,.72],[0,0,0],g,12);for(const y of[.72,2.4])S.box(1.75,.12,.14,'#e8ecff',[0,y,.72],[0,0,0],g);for(const x of[-1.05,1.05])for(const y of[.45,1.1,2,2.7])S.add(new THREE.SphereGeometry(.07,10,8),'#ffc23c',[x,y,.8],[0,0,0],1,g);
  lock(S,'#ffb62e',.66,[0,.78,1.0],g);
  const b=baker(S,[-.82,0,1.2],{ry:.35,sc:1.1});arm(b,1,-2.0,.3);arm(b,0,-.2,-.35);key(S,[-.3,2.0,1.95],.62,[0,0,-.5]);S.dust(36,'#ffe2a0',[-3,.4,-1,3,4,3],.045);return S},
 change(){const S=roomShot({light:'#ffc88a',cam:[[.1,2.6,12.9],[.1,2.6,12.9],[0,2.1,0],[0,2.1,0]]});kitchen(S,{a:'#8fb8b0',b:'#4f7f86',sh:[[-2.5,3.2,1.8],[2.6,3.2,1.6]],la:[[-1.9,4.3]]});
  // recipe board
  const T=tex(900,1080,(x,w,h)=>{x.fillStyle='#fff3d6';x.fillRect(0,0,w,h);x.strokeStyle='#c4262e';x.lineWidth=16;x.strokeRect(26,26,w-52,h-52);x.textAlign='center';x.fillStyle='#c4262e';x.font='400 128px LilitaOne';x.fillText('CAKE RECIPE',w/2,180);x.fillStyle='#3a2450';x.textAlign='left';x.font='400 108px LilitaOne';x.fillText('4 eggs',100,350);x.fillText('2 cups flour',100,500);x.fillStyle='#a898a8';x.fillText('2 cups sugar',100,650);x.strokeStyle='#e2202c';x.lineWidth=20;x.lineCap='round';x.beginPath();x.moveTo(80,622);x.lineTo(735,604);x.stroke();x.fillStyle='#e2202c';x.font='400 160px LilitaOne';x.save();x.translate(100,850);x.rotate(-.05);x.fillText('2 cups SALT',0,0,600);x.restore()});
  const g=S.grp([.42,0,-1.3],[0,-.04,0]);for(const s of[-1,1])S.box(.13,3.7,.13,'#7a3f26',[s*1,1.7,-.2],[-.05,0,s*.05],g);S.box(2.55,3.02,.12,'#7a3f26',[0,2.02,-.03],[0,0,0],g);pic(S,T,2.35,2.82,[0,2.02,.05],[0,0,0],g);S.box(2.7,.14,.4,'#5a2c20',[0,.52,.1],[0,0,0],g);
  const t=crook(S,[2.12,0,.1],{ry:-.75,sc:1.14});arm(t,0,-1.75,.15);arm(t,1,.1,.3);const m=S.grp([1.5,1.5,-.1],[0,0,1.15]);S.cyl(.07,.07,.6,'#e2202c',[0,0,0],[0,0,0],m,14);S.add(new THREE.ConeGeometry(.07,.16,14),'#fff0d8',[0,.37,0],[0,0,0],1,m);
  // counter and the unaware baker
  S.box(2.3,.95,1.0,'#a85a34',[-1.65,.47,1.5]);S.box(2.5,.12,1.2,'#ffe0b0',[-1.65,1,1.5]);cake(S,[-1.02,1.06,1.65],.74);S.cyl(.17,.2,.46,'#f4f7ff',[-1.98,1.29,1.85]);S.cyl(.1,.17,.12,'#8d90b8',[-1.98,1.57,1.85]);pic(S,text('SALT',{w:256,h:140,px:100,c:'#c4262e',bg:'#ffffff'}),.36,.2,[-1.98,1.3,2.07]);
  const b=baker(S,[-1.75,0,.45],{ry:-.1,sc:1.12});arm(b,0,-.9,-.1);arm(b,1,-1.0,.1);S.dust(30,'#ffe2a0',[-3,.4,-1,3,4,3],.045);return S},
 open(){const S=dusk({bg:sky([[0,'#3f7fd0'],[.4,'#8fc4ee'],[.7,'#ffe0b8'],[1,'#fff0d0']],{clouds:26,cloud:'#ffffff',cy:.2}),light:'#fff0c8',shade:'#8a86cc',fog:['#c8d8f0',22,80],cam:[[.1,2.6,12.9],[.1,2.6,12.9],[0,2.1,0],[0,2.1,0]]});shop(S,{sign:0});
  // a mob of identical fakes jams the door
  const Q=[[-1.55,-.35],[-.78,-.5],[0,-.55],[.8,-.45],[1.55,-.3],[-1.15,.35],[-.38,.28],[.42,.3],[1.2,.38],[-.75,1.0],[.05,1.02]];seed(12);Q.forEach(([x,z],i)=>{const t=crook(S,[x*.8+.05,z<0?.18:.02,z],{ry:rr(-.5,.5),sc:1.0+rr(-.03,.06),mood:i%3?'smug':'happy'});arm(t,i%2,-2.5+rr(-.2,.4),(i%2?1:-1)*.25)});
  const b=baker(S,[-1.95,0,1.75],{ry:.4,sc:1.06,mood:'shock'});arm(b,0,-2.7,-.35);arm(b,1,-2.7,.35);
  const c=person(S,[1.95,0,1.75],{ry:-.7,sc:1.05,style:'long',skin:'#8a5432',cloth:'#2f9a92',skirt:'#5a3f8a',bag:'#ffc23c'});face(S,c,'worry');return S},
 recap(){const S=roomShot({cam:[[.1,2.6,12.9],[.1,2.6,12.9],[0,2.1,0],[0,2.1,0]]});kitchen(S,{a:'#c88ab0',b:'#80487c',sh:[[-2.4,3.35,2.1],[2.4,3.35,2.1]],la:[[-2.35,4.6],[2.35,4.6]]});
  {const b=baker(S,[.9,.5,-.5],{ry:-.08,sc:1.12});arm(b,0,-.5,-.2);arm(b,1,-.5,.2)}S.box(5.7,1.05,1.3,'#a85a34',[0,.52,1]);for(let i=0;i<9;i++)S.box(.06,1,.04,'#7a3f26',[-2.6+i*.65,.5,1.67]);S.box(6,.14,1.55,'#ffe0b0',[0,1.1,1]);
  [['C','#ffc23c',-1.75],['I','#ff8a9a',0],['A','#6ad8c0',1.75]].forEach(([l,c,x])=>{const g=S.grp([x,1.17,1.15]);S.cyl(.5,.56,.09,'#fff6ea',[0,.05,0],[0,0,0],g,30);S.cyl(.52,.52,.56,'#c98548',[0,.37,0],[0,0,0],g,32);S.cyl(.56,.56,.18,c,[0,.68,0],[0,0,0],g,32);for(let i=0;i<12;i++){const a=i*.5236;S.add(new THREE.SphereGeometry(.095,10,8),c,[Math.cos(a)*.5,.56-(i%3)*.05,Math.sin(a)*.5],[0,0,0],[1,1.5,1],g)}
   if(l==='C')lock(S,'#ffb62e',.52,[0,1.08,0],g);if(l==='I')check(S,'#fffaf0',.62,[0,1.02,0],g);if(l==='A'){S.box(.86,.46,.09,'#5a2c20',[0,1.12,0],[0,0,0],g);pic(S,text('OPEN',{w:512,h:256,px:180,bg:'#fff4e2',c:'#18806c'}),.76,.38,[0,1.12,.06],[0,0,0],g);S.cyl(.03,.03,.3,'#5a2c20',[0,.85,0],[0,0,0],g,8)}});
  S.dust(40,'#ffe2a0',[-3,.4,-1,3,4,3],.045);return S}
};
