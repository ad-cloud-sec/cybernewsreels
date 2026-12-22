// Film kit: hand-drawn look (hard two-tone light, ink lines from depth, painted skies). Shared props for all shots.
import * as THREE from 'three';
let s0=7; export const seed=n=>{s0=n}; export const rnd=()=>{s0=(s0*16807)%2147483647;return (s0-1)/2147483646};
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,x)=>a+(b-a)*x, sg=(t,a,b)=>cl((t-a)/(b-a));
export const io=x=>{x=cl(x);return x*x*(3-2*x)}, out=x=>1-Math.pow(1-cl(x),3);
const V=a=>new THREE.Vector3(...a), D=new THREE.Object3D();
const ramp=(()=>{const t=new THREE.DataTexture(new Uint8Array([0,0,0,255,150,150,150,255,255,255,255,255,255,255,255,255]),4,1);t.minFilter=t.magFilter=THREE.NearestFilter;t.needsUpdate=true;return t})();
export const toon=(color,o={})=>new THREE.MeshToonMaterial({color,gradientMap:ramp,side:THREE.DoubleSide,...o});
export const flat=(color,o={})=>new THREE.MeshBasicMaterial({color,fog:false,...o});
export const glowTex=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d'),g=x.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.45)');g.addColorStop(.6,'rgba(255,255,255,.12)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,256,256);return new THREE.CanvasTexture(c)})();
export const tex=(w,h,f,rx=1,ry=1)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=4;return t};
// carved wall: columns of circuit glyphs
export const glyph=(base,ink,rx=1,ry=1,sd=3)=>{seed(sd);return tex(1024,1024,(x,w,h)=>{x.fillStyle=base;x.fillRect(0,0,w,h);
 for(let i=0;i<60;i++){x.globalAlpha=.05;x.fillStyle=rnd()>.5?'#000':'#fff';x.fillRect(rnd()*w,rnd()*h,60+rnd()*260,20+rnd()*90)}x.globalAlpha=1;
 x.strokeStyle=ink;x.fillStyle=ink;x.lineCap='round';
 for(let c=0;c<8;c++){const X=c*128;x.lineWidth=7;x.beginPath();x.moveTo(X+2,0);x.lineTo(X+2,h);x.stroke();x.lineWidth=5;
  for(let r=0;r<11;r++){const Y=r*93+12,k=Math.floor(rnd()*8),m=X+64;x.beginPath();
   if(k==0){x.arc(m,Y+36,24,0,7);x.moveTo(m+8,Y+36);x.arc(m,Y+36,8,0,7)}
   else if(k==1){x.moveTo(X+26,Y+16);x.lineTo(m,Y+16);x.lineTo(m,Y+58);x.lineTo(X+102,Y+58);x.moveTo(X+26,Y+58);x.arc(X+30,Y+58,5,0,7)}
   else if(k==2){x.rect(X+32,Y+12,64,48);x.moveTo(X+32,Y+36);x.lineTo(X+96,Y+36);x.moveTo(m,Y+12);x.lineTo(m,Y+60)}
   else if(k==3){x.moveTo(X+26,Y+58);x.lineTo(m,Y+12);x.lineTo(X+102,Y+58);x.closePath()}
   else if(k==4){for(let j=0;j<4;j++){x.moveTo(X+34+j*20,Y+14);x.lineTo(X+34+j*20,Y+58)}}
   else if(k==5){x.moveTo(X+24,Y+36);x.quadraticCurveTo(m,Y-4,X+104,Y+36);x.quadraticCurveTo(m,Y+76,X+24,Y+36);x.moveTo(m+9,Y+36);x.arc(m,Y+36,9,0,7)}
   else if(k==6){x.arc(m,Y+28,15,0,7);x.moveTo(m,Y+43);x.lineTo(m,Y+66);x.lineTo(m+16,Y+66);x.moveTo(m,Y+55);x.lineTo(m+12,Y+55)}
   else{x.moveTo(X+26,Y+24);for(let j=0;j<5;j++)x.lineTo(X+34+j*16,Y+(j%2?20:52))}
   x.stroke()}}},rx,ry)};
export const sky=(stops,o={})=>tex(540,960,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);stops.forEach(([p,c])=>g.addColorStop(p,c));x.fillStyle=g;x.fillRect(0,0,w,h);seed(o.sd||5);
 if(o.stars)for(let i=0;i<o.stars;i++){x.globalAlpha=.3+rnd()*.7;x.fillStyle=o.star||'#ffe9bd';x.beginPath();x.arc(rnd()*w,rnd()*h*.62,rnd()*1.7+.4,0,7);x.fill()}
 if(o.clouds){for(let i=0;i<o.clouds;i++){const y=h*(o.cy||.3)+rnd()*h*.26,X=rnd()*w,L=80+rnd()*240;x.globalAlpha=.16+rnd()*.3;x.fillStyle=o.cloud;x.beginPath();x.ellipse(X,y,L,4+rnd()*13,0,0,7);x.fill()}}
 x.globalAlpha=1;if(o.sun){const [sx,sy,r,c]=o.sun;const q=x.createRadialGradient(sx*w,sy*h,r,sx*w,sy*h,r*5);q.addColorStop(0,c+'aa');q.addColorStop(1,c+'00');x.fillStyle=q;x.fillRect(0,0,w,h);x.fillStyle=c;x.beginPath();x.arc(sx*w,sy*h,r,0,7);x.fill()}});

export class Shot{
 constructor(o={}){const s=this.s=new THREE.Scene();this.g=s;this.fx=[];s.background=typeof o.bg==='string'?new THREE.Color(o.bg):o.bg;if(o.fog)s.fog=new THREE.Fog(o.fog[0],o.fog[1],o.fog[2]);
  this.cam=new THREE.PerspectiveCamera(o.fov||36,1080/1920,.3,400);
  this.amb=new THREE.AmbientLight(o.shade||'#3a3a78',o.ambI??3.1);s.add(this.amb);
  const L=this.sun=new THREE.DirectionalLight(o.light||'#ffc66b',o.sunI??3.2);L.position.set(...(o.from||[6,10,6]));L.target.position.set(...(o.at||[0,0,0]));L.castShadow=true;const r=o.r||12,c=L.shadow.camera;c.left=-r;c.right=r;c.top=r;c.bottom=-r;c.near=.5;c.far=120;L.shadow.mapSize.set(2048,2048);L.shadow.bias=-.0006;L.shadow.normalBias=.03;s.add(L,L.target);
  this.ink=o.ink||'#160d1e';this.inkA=o.inkA??1;this.path=o.cam}
 add(geo,mat,p=[0,0,0],r=[0,0,0],sc=1,par){const m=new THREE.Mesh(geo,typeof mat==='string'?toon(mat):mat);m.position.set(...p);m.rotation.set(...r);if(typeof sc==='number')m.scale.setScalar(sc);else m.scale.set(...sc);m.castShadow=m.receiveShadow=!(m.material.isMeshBasicMaterial);(par||this.s).add(m);return m}
 box(w,h,d,mat,p,r,par){return this.add(new THREE.BoxGeometry(w,h,d),mat,p,r,1,par)}
 cyl(a,b,h,mat,p,r,par,n=28){return this.add(new THREE.CylinderGeometry(a,b,h,n),mat,p,r,1,par)}
 floor(mat,w=80,d=80,y=0){return this.add(new THREE.PlaneGeometry(w,d),mat,[0,y,0],[-Math.PI/2,0,0])}
 grp(p=[0,0,0],r=[0,0,0]){const g=new THREE.Group();g.position.set(...p);g.rotation.set(...r);this.s.add(g);return g}
 glow(c,sz,p,op=.8,par){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:c,transparent:true,opacity:op,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));m.scale.set(sz,sz,1);m.position.set(...p);(par||this.s).add(m);return m}
 pt(c,i,d,p,par){const l=new THREE.PointLight(c,i,d,1.2);l.position.set(...p);(par||this.s).add(l);return l}
 inst(geo,mat,n,shadow=true){const m=new THREE.InstancedMesh(geo,typeof mat==='string'?toon(mat):mat,n);m.frustumCulled=false;m.castShadow=shadow;m.receiveShadow=true;this.s.add(m);m.put=(i,p,r=[0,0,0],sc=1)=>{D.position.set(...p);D.rotation.set(...r);D.scale.setScalar(sc);D.updateMatrix();m.setMatrixAt(i,D.matrix)};return m}
 dust(n,c,b,sz=.05){seed(9);const m=this.inst(new THREE.IcosahedronGeometry(sz*.5,0),flat(c,{depthWrite:false,transparent:true,opacity:.85}),n,false);const q=[...Array(n)].map(()=>[lerp(b[0],b[3],rnd()),lerp(b[1],b[4],rnd()),lerp(b[2],b[5],rnd()),rnd()*6,.4+rnd()]);
  this.fx.push(t=>{q.forEach((e,i)=>{const h=b[4]-b[1];m.put(i,[e[0]+Math.sin(t*.5+e[3])*.4,b[1]+((e[1]-b[1]+t*.25*e[4])%h),e[2]],[0,0,0],.4+.6*Math.abs(Math.sin(t+e[3])))});m.instanceMatrix.needsUpdate=true});return m}
 move(k){const [p0,p1,l0,l1]=this.path;this.cam.position.lerpVectors(V(p0),V(p1),k);const l=V(l0).lerp(V(l1||l0),k);this.cam.lookAt(l)}
 tick(lt,d,t){const k=lerp(cl(lt/d),io(lt/d),.5);if(this.path)this.move(k);this.fx.forEach(f=>f(lt,d,k,t))}
}
// draped cloak figure, dark curls, always seen from behind or far (no face)
export function hero(S,p,o={}){const g=S.grp(p,[0,o.ry||0,0]),N=72,M=26,geo=new THREE.BufferGeometry(),P=new Float32Array((N+1)*(M+1)*3),I=[];
 for(let j=0;j<M;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i,b=a+N+1;I.push(a,b,a+1,b,b+1,a+1)}
 geo.setAttribute('position',new THREE.BufferAttribute(P,3));geo.setIndex(I);
 const cloth=S.add(geo,o.cloth||'#fff0cf',[0,0,0],[0,0,0],1,g),R=[[0,.40],[.25,.37],[.5,.33],[.66,.29],[.78,.27],[.88,.25],[.94,.19],[1,.075]];
 const prof=y=>{for(let i=1;i<R.length;i++)if(y<=R[i][0])return lerp(R[i-1][1],R[i][1],(y-R[i-1][0])/(R[i][0]-R[i-1][0]));return .07};
 const skin=o.skin||'#a5622f',hair=o.hair||'#1b1220';
 S.cyl(.055,.07,.16,skin,[0,1.52,0],[0,0,0],g,14);const hd=S.add(new THREE.SphereGeometry(.125,24,18),skin,[0,1.69,.02],[0,0,0],[.92,1.12,1],g);
 seed(21);const cu=[];for(let i=0;i<34;i++){const a=rnd()*6.28,e=rnd()*1.9-.35,rr=.115;const x=Math.cos(a)*Math.cos(e)*rr,y=Math.sin(e)*rr*1.12,z=Math.sin(a)*Math.cos(e)*rr;if(z>.05&&y<.05)continue;S.add(new THREE.SphereGeometry(.052+rnd()*.022,10,8),hair,[x,1.715+y,z-.01],[0,0,0],1,g)}
 // shoulder sash
 const sash=S.add(new THREE.TorusGeometry(.262,.034,8,40),o.sash||'#d8552c',[0,1.2,0],[1.25,.55,0],[1,1.25,1],g);
 const f1=S.add(new THREE.SphereGeometry(.07,12,8),skin,[-.1,.04,.05],[0,0,0],[.8,.6,1.7],g),f2=S.add(new THREE.SphereGeometry(.07,12,8),skin,[.1,.04,.05],[0,0,0],[.8,.6,1.7],g);
 let arm=null;if(o.arm){arm=new THREE.Group();arm.position.set(.2,1.36,.02);g.add(arm);S.cyl(.045,.055,.5,skin,[0,.02,.27],[Math.PI/2,0,0],arm,12);S.add(new THREE.SphereGeometry(.06,12,10),skin,[0,.02,.55],[0,0,0],1,arm);S.cyl(.11,.09,.26,o.cloth||'#fff0cf',[0,0,.08],[Math.PI/2,0,0],arm,16)}
 g.arm=arm;g.step=(t,walk=1)=>{const w=t*5.2;g.position.y=p[1]+Math.abs(Math.sin(w))*.035*walk;for(let j=0;j<=M;j++){const y=j/M,q=Math.pow(1-y,1.3);for(let i=0;i<=N;i++){const a=i/N*Math.PI*2,k=(j*(N+1)+i)*3;
   const f=Math.sin(a*9+y*2.2)*.055*q+Math.sin(a*5-y*5+1)*.04*q+Math.sin(a*14+y*7)*.016*q+Math.sin(a*2+w)*.05*q*walk;const r=prof(y)+f;const sw=Math.sin(t*2.1+y*3)*.045*q;
   P[k]=Math.sin(a)*r*1.08+sw;P[k+1]=.05+y*1.45-(j==0?Math.sin(a*9)*.02:0);P[k+2]=Math.cos(a)*r*.86-q*.10*walk}}
  geo.attributes.position.needsUpdate=true;geo.computeVertexNormals();f1.position.z=.05+Math.sin(w)*.17*walk;f2.position.z=.05-Math.sin(w)*.17*walk;f1.position.y=.04+Math.max(0,Math.cos(w))*.08*walk;f2.position.y=.04+Math.max(0,-Math.cos(w))*.08*walk};
 g.step(0,0);geo.computeBoundingSphere();cloth.frustumCulled=false;return g}
// colossal seated guardian with a plain mask and a lamp
export function guardian(S,p,ry,o={}){const g=S.grp(p,[0,ry,0]),m=toon(o.stone||'#c98a3d',{map:o.map}),d=o.dark||'#23264d',a=(w,h,dd,mm,q,r)=>S.box(w,h,dd,mm,q,r,g);
 a(3.4,1.6,3.6,m,[0,.8,0]);a(2.8,3.2,1,m,[0,3,-1.3]);a(2.3,.9,2.4,d,[0,2,.1]);a(.85,2.1,.85,m,[-.65,1.1,1.6]);a(.85,2.1,.85,m,[.65,1.1,1.6]);
 S.cyl(.95,.75,2.5,m,[0,3.6,-.2],[0,0,0],g,8);a(2.9,.6,1.1,d,[0,4.75,-.2]);S.cyl(.33,.4,.5,m,[0,5.15,-.2],[0,0,0],g,10);
 const h=new THREE.Group();h.position.set(0,5.2,-.15);g.add(h);S.add(new THREE.CylinderGeometry(.62,.42,1.35,8),m,[0,.75,.1],[0,0,0],[1,1,.95],h);S.box(1.95,1.5,.5,d,[0,.62,-.25],[0,0,0],h);S.cyl(.66,.72,.28,'#e8b04a',[0,1.42,.05],[0,0,0],h,8);
 const eye=flat(o.eye||'#ffd982');S.box(.3,.075,.06,eye,[-.22,.86,.68],[0,0,.12],h);S.box(.3,.075,.06,eye,[.22,.86,.68],[0,0,-.12],h);
 a(.5,.5,2,m,[-1.15,3.1,.75],[.1,0,0]);a(.5,.5,2,m,[1.15,3.1,.75],[.1,0,0]);const lamp=S.add(new THREE.OctahedronGeometry(.42),flat(o.lamp||'#ffcf5a'),[0,3.65,1.85],[0,0,0],1,g),lg=S.glow(o.lamp||'#ffb640',4,[0,3.65,2],.8,g);
 g.head=h;g.eye=eye;g.lamp=lamp;g.lg=lg;g.setC=c=>{eye.color.set(c);lamp.material.color.set(c);lg.material.color.set(c)};return g}
export function mask(S,p,o={}){ // faceless intruder: tall black drape + pale mask
 const g=S.grp(p,[0,o.ry||0,0]);const m=o.col||'#17101f';const pts=[[.02,0],[.62,0],[.5,.6],[.36,1.3],[.3,1.75],[.31,1.95],[.24,2.2],[.02,2.34]].map(a=>new THREE.Vector2(...a));const b=S.add(new THREE.LatheGeometry(pts,26),m,[0,0,0],[0,0,0],1,g);
 const q=b.geometry.attributes.position;for(let i=0;i<q.count;i++){const y=q.getY(i),a=Math.atan2(q.getX(i),q.getZ(i)),f=1+Math.sin(a*7)*.12*cl(1-y/1.9);q.setX(i,q.getX(i)*f);q.setZ(i,q.getZ(i)*f)}b.geometry.computeVertexNormals();
 S.add(new THREE.SphereGeometry(.2,20,16),flat(o.face||'#f3e3c4'),[0,2,.15],[0,0,0],[.86,1.18,.6],g);const e=flat(o.eye||'#e3262e');S.box(.1,.028,.03,e,[-.075,2.03,.265],[0,0,-.25],g);S.box(.1,.028,.03,e,[.075,2.03,.265],[0,0,.25],g);return g}
export const steps=(S,n,w,p,mat,h=.22,d=.55)=>{for(let i=0;i<n;i++)S.box(w,h,d*(n-i)*2,mat,[p[0],p[1]+h*(i+.5),p[2]-d*i*0],[0,0,0])};
export const coinGeo=()=>new THREE.CylinderGeometry(.16,.16,.05,16);
export function shaft(S,p,r,w,h,c,op=.25){const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:op,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,fog:false}));m.position.set(...p);m.rotation.set(...r);S.s.add(m);return m}
export {THREE};
