// More shared props: people, text planes, letters, a plain phone, cameras that keep the subject between headline and captions.
import {THREE,Shot,hero,guardian,mask,glyph,sky,toon,flat,shaft,tex,seed,rnd,cl,lerp,sg,io,out} from './kit.js';
export const PI=Math.PI;
// d = distance, h = how tall the subject is. Feet land just above the captions, top just below the headline.
export const cam=(d,h=.136*14,o={})=>{const l=o.l??Math.min(h*.5,.13*d),x=o.x??1,y=o.y??2.6;return[[x,y,d+.9],[-x*.4,y+.1,d-.5],[o.lx||0,l,0],[o.lx||0,l+.08,0]]};
export const word=(t,c,bg,o={})=>tex(o.w||512,o.h||512,(x,w,h)=>{if(bg){x.fillStyle=bg;x.fillRect(0,0,w,h)}x.fillStyle=c;x.font=`${o.px||380}px Anton`;x.textAlign='center';x.textBaseline='middle';x.fillText(t,w/2,h/2+(o.dy??18))});
export const plane=(S,w,h,mat,p,r=[0,0,0],par)=>S.add(new THREE.PlaneGeometry(w,h),mat,p,r,1,par);
export const label=(S,t,c,w,h,p,par,o={})=>plane(S,w,h,flat('#ffffff',{map:word(t,c,null,o),transparent:true,depthWrite:false}),p,[0,0,0],par);
export const rbox=(w,h,d,r=.2)=>{const s=new THREE.Shape(),a=w/2,b=h/2;s.moveTo(-a+r,-b);s.lineTo(a-r,-b);s.quadraticCurveTo(a,-b,a,-b+r);s.lineTo(a,b-r);s.quadraticCurveTo(a,b,a-r,b);s.lineTo(-a+r,b);s.quadraticCurveTo(-a,b,-a,b-r);s.lineTo(-a,-b+r);s.quadraticCurveTo(-a,-b,-a+r,-b);const g=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:10});g.translate(0,0,-d/2);return g};
const pg=new THREE.LatheGeometry([[.02,0],[.4,0],[.34,.5],[.28,1],[.25,1.25],[.12,1.42],[.02,1.44]].map(a=>new THREE.Vector2(...a)),22);
export function person(S,p,o={}){const g=S.grp(p,[0,o.ry||0,0]);g.scale.setScalar(o.sc||1);S.add(pg,o.cloth||'#e9d3a8',[0,0,0],[0,0,0],1,g);S.add(new THREE.SphereGeometry(.2,18,14),o.skin||'#b87a4a',[0,1.6,0],[0,0,0],[.92,1.1,1],g);S.add(new THREE.SphereGeometry(.215,18,12,0,6.3,0,1.75),o.hair||'#241828',[0,1.63,-.03],[-.35,0,0],[1,1.08,1.05],g);
 g.bob=(t,k=1)=>{g.position.y=p[1]+Math.abs(Math.sin(t*3))*.05*k;g.rotation.z=Math.sin(t*1.7)*.025*k};return g}
export const envTex=(a='#f6ead0',b='#b8482f',seal=true)=>tex(320,220,(x,w,h)=>{x.fillStyle=a;x.fillRect(0,0,w,h);x.strokeStyle='#4a3040';x.lineWidth=7;x.strokeRect(4,4,w-8,h-8);x.beginPath();x.moveTo(6,8);x.lineTo(w/2,h*.58);x.lineTo(w-6,8);x.stroke();if(seal){x.fillStyle=b;x.beginPath();x.arc(w/2,h*.56,24,0,7);x.fill()}});
export function letters(S,n,f,o={}){const m=S.inst(new THREE.BoxGeometry(.62*(o.sc||1),.42*(o.sc||1),.035),toon('#ffffff',{map:envTex(o.a,o.b)}),n);seed(o.sd||12);const q=[...Array(n)].map(()=>[rnd(),rnd(),rnd(),rnd()]);S.fx.push((lt,d)=>{q.forEach((e,i)=>{const[p,r,s]=f(e,lt,d,i);m.put(i,p,r,s??1)});m.instanceMatrix.needsUpdate=true});return m}
// thief: kit mask with a face that clears the hood
export function thief(S,p,o={}){const g=mask(S,p,o);S.add(new THREE.SphereGeometry(.23,20,16),flat(o.face||'#f7ead0'),[0,2,.2],[0,0,0],[.86,1.15,.75],g);const e=flat(o.eye||'#e3262e');for(const s of[-1,1])S.box(.12,.045,.04,e,[s*.085,2.04,.37],[0,0,s*.25],g);return g}
// plain slab phone, no brand features
export function phone(S,p,h,o={}){const w=h*.49,g=S.grp(p,[0,o.ry||0,0]);S.add(rbox(w,h,h*.045,h*.06),o.body||'#2a3350',[0,0,0],[0,0,0],1,g);const s=S.add(rbox(w*.92,h*.945,.02,h*.045),flat(o.scr||'#7ad0ff'),[0,0,h*.0235],[0,0,0],1,g);g.scr=s;g.w=w;g.z=h*.0235+.02;return g}
export const check=(S,c,s,p,par)=>{const g=S.grp(p);par&&par.add(g);const m=typeof c==='string'?flat(c):c;S.box(s*.22,s*.62,s*.16,m,[-s*.27,-s*.1,0],[0,0,PI/4],g);S.box(s*.22,s*1.1,s*.16,m,[s*.17,s*.08,0],[0,0,-PI/4],g);return g};
export const lock=(S,c,s,p,par)=>{const g=S.grp(p);par&&par.add(g);S.box(s,s*.82,s*.34,c,[0,0,0],[0,0,0],g);S.add(new THREE.TorusGeometry(s*.32,s*.085,10,26,PI),'#f0f4f8',[0,s*.42,0],[0,0,0],1,g);S.box(s*.13,s*.3,s*.08,'#1b1430',[0,-s*.04,s*.18],[0,0,0],g);return g};
export {THREE,Shot,hero,guardian,mask,glyph,sky,toon,flat,shaft,tex,seed,rnd,cl,lerp,sg,io,out};
