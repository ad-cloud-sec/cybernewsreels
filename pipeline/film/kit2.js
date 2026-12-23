// More shared props: people, text planes, letters, a plain phone, cameras that keep the subject between headline and captions.
import {THREE,Shot,sky,toon,flat,shaft,tex,seed,rnd,cl,lerp,sg,io,out} from './kit.js';
export const PI=Math.PI;
// d = distance, h = how tall the subject is. Feet land just above the captions, top just below the headline.
export const cam=(d,h=.136*14,o={})=>{const l=o.l??Math.min(h*.5,.13*d),x=o.x??1,y=o.y??2.6;return[[x,y,d+.9],[-x*.4,y+.1,d-.5],[o.lx||0,l,0],[o.lx||0,l+.08,0]]};
export const word=(t,c,bg,o={})=>tex(o.w||512,o.h||512,(x,w,h)=>{if(bg){x.fillStyle=bg;x.fillRect(0,0,w,h)}x.fillStyle=c;x.font=`${o.px||380}px Anton`;x.textAlign='center';x.textBaseline='middle';x.fillText(t,w/2,h/2+(o.dy??18))});
export const plane=(S,w,h,mat,p,r=[0,0,0],par)=>S.add(new THREE.PlaneGeometry(w,h),mat,p,r,1,par);
export const label=(S,t,c,w,h,p,par,o={})=>plane(S,w,h,flat('#ffffff',{map:word(t,c,null,o),transparent:true,depthWrite:false}),p,[0,0,0],par);
export const rbox=(w,h,d,r=.2)=>{const s=new THREE.Shape(),a=w/2,b=h/2;s.moveTo(-a+r,-b);s.lineTo(a-r,-b);s.quadraticCurveTo(a,-b,a,-b+r);s.lineTo(a,b-r);s.quadraticCurveTo(a,b,a-r,b);s.lineTo(-a+r,b);s.quadraticCurveTo(-a,b,-a,b-r);s.lineTo(-a,-b+r);s.quadraticCurveTo(-a,-b,-a+r,-b);const g=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:10});g.translate(0,0,-d/2);return g};
// Modern people. No robes, cloaks or sashes: clothes come from the story's real world.
let FIT={}; export const outfit=o=>{FIT=o};
const cap=(r,l)=>new THREE.CapsuleGeometry(r,l,6,16), stripes=(a,b,n=6)=>tex(64,256,(x,w,h)=>{for(let i=0;i<n*2;i++){x.fillStyle=i%2?a:b;x.fillRect(0,i*h/n/2,w,h/n/2+1)}});
export function human(S,p,o={}){o={...FIT,...o};const g=S.grp(p,[0,o.ry||0,0]);g.scale.setScalar(o.sc||1);const top=o.stripe?toon('#ffffff',{map:stripes(o.stripe[0],o.stripe[1])}):toon(o.cloth||'#ff6a4a'),leg=o.legs||'#34406e',skin=o.skin||'#b87a4a',hair=o.hair||'#2a1a22',A=(q,m,x,r=[0,0,0],sc=1,par=g)=>S.add(q,m,x,r,sc,par);
 const L=[-1,1].map(s=>{const k=new THREE.Group();k.position.set(s*.125,.82,0);g.add(k);if(o.skirt){A(cap(.075,.5),skin,[0,-.42,0],[0,0,0],1,k)}else A(cap(.105,.56),leg,[0,-.38,0],[0,0,0],1,k);A(rbox(.2,.13,.36,.05),o.shoe||'#f4f0ea',[0,-.75,.06],[0,0,0],1,k);return k});
 if(o.skirt)A(new THREE.CylinderGeometry(.2,.36,.5,20),o.skirt,[0,.72,0],[0,0,0],[1,1,.8]);
 A(cap(.235,.3),top,[0,1.13,0],[0,0,0],[1.08,1,.74]);if(!o.skirt)A(new THREE.CylinderGeometry(.235,.235,.1,22),top,[0,.86,0],[0,0,0],[1.08,1,.76]);
 const arms=[-1,1].map(s=>{const k=new THREE.Group();k.position.set(s*.29,1.36,0);k.rotation.z=s*.13;g.add(k);A(cap(.078,.42),top,[0,-.25,0],[0,0,0],1,k);A(new THREE.SphereGeometry(.082,12,10),o.glove||skin,[0,-.56,0],[0,0,0],1,k);return k});
 A(new THREE.CylinderGeometry(.07,.08,.14,12),skin,[0,1.5,0]);const hd=new THREE.Group();hd.position.set(0,1.73,0);g.add(hd);const H=(q,m,x,r,sc)=>A(q,m,x,r||[0,0,0],sc||1,hd);
 H(new THREE.SphereGeometry(.21,24,18),skin,[0,0,0],0,[.94,1.06,.96]);for(const s of[-1,1]){H(new THREE.SphereGeometry(.03,8,8),flat('#1a1220'),[s*.075,.01,.19]);H(new THREE.SphereGeometry(.045,8,8),skin,[s*.2,-.01,0])}
 const hs=o.style||'short';if(hs!=='bald')H(new THREE.SphereGeometry(.226,22,14,0,6.3,0,1.6),hair,[0,.035,-.02],[-.42,0,0],[.98,1.06,1.02]);
 if(hs==='curly'){seed(5);for(let i=0;i<16;i++){const a=rnd()*6.28,e=rnd()*1.2+.2;H(new THREE.SphereGeometry(.075,8,8),hair,[Math.cos(a)*Math.cos(e)*.2,.07+Math.sin(e)*.2,Math.sin(a)*Math.cos(e)*.2-.03])}}
 if(hs==='long')H(cap(.17,.2),hair,[0,-.13,-.1],0,[1.15,1,.6]);if(hs==='bun')H(new THREE.SphereGeometry(.1,12,10),hair,[0,.24,-.1]);
 if(o.hat==='cap'){H(new THREE.SphereGeometry(.24,22,12,0,6.3,0,1.45),o.hatc||'#2f8f8a',[0,.06,0]);H(new THREE.CylinderGeometry(.19,.19,.03,20,1,false,-PI/2,PI),o.hatc||'#2f8f8a',[0,.09,.14],0,[1,1,1.15])}
 if(o.hat==='beanie'){H(new THREE.SphereGeometry(.24,22,12,0,6.3,0,1.5),o.hatc||'#e8503a',[0,.05,-.01]);H(new THREE.TorusGeometry(.215,.045,8,24),o.hatb||o.hatc||'#e8503a',[0,.08,-.01],[PI/2,0,0]);if(o.pom)H(new THREE.SphereGeometry(.075,10,8),'#fff4e0',[0,.33,-.01])}
 if(o.eyemask){H(new THREE.TorusGeometry(.19,.055,8,28),'#17141f',[0,.015,.012],[PI/2,0,0],[1,1,1.3]);for(const s of[-1,1])H(new THREE.SphereGeometry(.042,8,8),flat('#fff8ea'),[s*.078,.015,.235])}
 if(o.hood)A(new THREE.TorusGeometry(.165,.075,10,24),top,[0,1.5,-.05],[1.2,0,0]);if(o.scarf)A(new THREE.TorusGeometry(.13,.065,10,24),o.scarf,[0,1.52,0],[PI/2,0,0]);
 if(o.pack){A(rbox(.4,.52,.2,.09),o.pack,[0,1.14,-.27]);A(rbox(.28,.2,.08,.05),o.pack,[0,1.02,-.4])}
 if(o.bag){A(rbox(.46,.36,.17,.06),o.bag,[.34,.86,.05],[0,PI/2,0]);A(new THREE.TorusGeometry(.36,.028,6,36),o.bag,[.02,1.17,0],[0,.35,.72],[.86,1.2,.9])}
 if(o.badge)A(rbox(.13,.17,.02,.02),flat('#fff8ea'),[0,1.08,.2]);
 let arm=null;if(o.arm){arms[1].visible=false;arm=new THREE.Group();arm.position.set(.27,1.36,.04);g.add(arm);A(cap(.078,.38),top,[0,0,.24],[PI/2,0,0],1,arm);A(new THREE.SphereGeometry(.082,12,10),o.glove||skin,[0,0,.54],[0,0,0],1,arm)}
 g.arm=arm;g.head=hd;g.arms=arms;g.step=(t,w=1)=>{const q=t*6;g.position.y=p[1]+Math.abs(Math.sin(q))*.04*w+Math.sin(t*2.2)*.008;L[0].rotation.x=Math.sin(q)*.55*w;L[1].rotation.x=-Math.sin(q)*.55*w;arms[0].rotation.x=-Math.sin(q)*.5*w;arms[1].rotation.x=Math.sin(q)*.5*w;hd.rotation.z=Math.sin(t*1.6)*.05};
 g.bob=(t,k=1)=>{g.position.y=p[1]+Math.abs(Math.sin(t*3))*.04*k;hd.rotation.y=Math.sin(t*1.3+p[0]*2)*.35;arms.forEach((a,i)=>a.rotation.x=Math.sin(t*2+i*2+p[0])*.12)};g.step(0,0);return g}
export const hero=human;
const CR=[{style:'short',skin:'#8a5432',legs:'#34406e'},{style:'long',skin:'#e0b088',hair:'#a8502a',skirt:'#5a3f8a'},{style:'curly',skin:'#6a3f28',legs:'#2a2f50'},{hat:'beanie',skin:'#c88a5a',hatc:'#ffb03a',legs:'#4a3a5a'},{style:'bun',skin:'#d8a078',hair:'#3a2420',legs:'#2f5a6a'},{style:'bald',skin:'#a06a44',legs:'#40406a',scarf:'#f0c050'},{style:'short',skin:'#f0c8a0',hair:'#d8a850',legs:'#3a3a5a'}];let cn=0;
export function person(S,p,o={}){const i=Math.abs(Math.round(p[0]*7+p[2]*13));return human(S,p,{arm:0,pack:null,hood:false,bag:null,hat:null,scarf:null,badge:false,...CR[i%CR.length],...o})}
export const thief=(S,p,o={})=>human(S,p,{pack:null,hood:false,bag:null,scarf:null,badge:false,style:'bald',skin:'#d8a078',stripe:['#17141f','#f4f0ea'],legs:'#17141f',shoe:'#17141f',glove:'#17141f',hat:'beanie',hatc:'#17141f',eyemask:true,...o});
export const envTex=(a='#f6ead0',b='#b8482f',seal=true)=>tex(320,220,(x,w,h)=>{x.fillStyle=a;x.fillRect(0,0,w,h);x.strokeStyle='#4a3040';x.lineWidth=7;x.strokeRect(4,4,w-8,h-8);x.beginPath();x.moveTo(6,8);x.lineTo(w/2,h*.58);x.lineTo(w-6,8);x.stroke();if(seal){x.fillStyle=b;x.beginPath();x.arc(w/2,h*.56,24,0,7);x.fill()}});
export function letters(S,n,f,o={}){const m=S.inst(new THREE.BoxGeometry(.62*(o.sc||1),.42*(o.sc||1),.035),toon('#ffffff',{map:envTex(o.a,o.b)}),n);seed(o.sd||12);const q=[...Array(n)].map(()=>[rnd(),rnd(),rnd(),rnd()]);S.fx.push((lt,d)=>{q.forEach((e,i)=>{const[p,r,s]=f(e,lt,d,i);m.put(i,p,r,s??1)});m.instanceMatrix.needsUpdate=true});return m}
// plain slab phone, no brand features
export function phone(S,p,h,o={}){const w=h*.49,g=S.grp(p,[0,o.ry||0,0]);S.add(rbox(w,h,h*.045,h*.06),o.body||'#2a3350',[0,0,0],[0,0,0],1,g);const s=S.add(rbox(w*.92,h*.945,.02,h*.045),flat(o.scr||'#7ad0ff'),[0,0,h*.0235],[0,0,0],1,g);g.scr=s;g.w=w;g.z=h*.0235+.02;return g}
export const check=(S,c,s,p,par)=>{const g=S.grp(p);par&&par.add(g);const m=typeof c==='string'?flat(c):c;S.box(s*.22,s*.62,s*.16,m,[-s*.27,-s*.1,0],[0,0,PI/4],g);S.box(s*.22,s*1.1,s*.16,m,[s*.17,s*.08,0],[0,0,-PI/4],g);return g};
export const lock=(S,c,s,p,par)=>{const g=S.grp(p);par&&par.add(g);S.box(s,s*.82,s*.34,c,[0,0,0],[0,0,0],g);S.add(new THREE.TorusGeometry(s*.32,s*.085,10,26,PI),'#f0f4f8',[0,s*.42,0],[0,0,0],1,g);S.box(s*.13,s*.3,s*.08,'#1b1430',[0,-s*.04,s*.18],[0,0,0],g);return g};
export {THREE,Shot,sky,toon,flat,shaft,tex,seed,rnd,cl,lerp,sg,io,out};
