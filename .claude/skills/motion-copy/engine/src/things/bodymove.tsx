/* BODYMOVE, layer one: recorded human movement (CMU motion capture, tools/mocap.py, library/bodymoves) that drives `Figure`. Joints, weight and timing are right by themselves; the drawing lies on top.
 *
 *   <Moved name="walk" t={t} x={200} y={640} k={1.2} yaw={80} id="anna" skin="#c8643c" top="jacket" feel="joy" light={..}/>       everything that is not named here goes to Figure
 *   const m=moveAt('ladder',t,{yaw:90}), q={id:'bo',t,...m.fig,skin:'#..'};  <g transform={at(m,x,y,k)}><Figure {...q}/></g>    when the scene needs the numbers (gripAt(q,'l'), inHand, reach on top)
 *
 * yaw    camera: 0 front, 38 three-quarter, 80 side (walks to the right), -80 to the left, 180 back. phase 0-1 of the clip, speed, start = second of the scene at which it begins, from/to = part of the clip (s)
 * mirror left and right change | big 1.0-1.5 exaggerates swing, lean and stride | lean=-15 straightens the back | hold=12 poses held (on twos) | mix=[name2,k] or list of them: k 0-1 blends into another move (feet may slide only while 0<k<1)
 * m      fig = props for Figure (body view hands reach) | x y s = travel and size in figure units | pt([forward,up,left]) = a place of the move in the figure's own numbers | dur, u = place in the clip
 * Travel is in the picture: put things at x + k*(travel). feetOf(name) = where and when the feet (hands) stand: steps, rungs. */
import React from 'react';
import {Figure,Ground,rig} from './figure';
import D from './bodymoves.json';
type V=number[];type Ch=Record<string,number>;
const U=118,R=Math.PI/180,C=Math.cos,S=Math.sin,H=Math.hypot,cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,wr=(a:number)=>((a+540)%360+360)%360-180;
const DB:any=D,COLS:string[]=DB.cols,isLen=(k:string)=>/^[xyz]$|^f[lr][xyz]$/.test(k),unit=(k:string)=>isLen(k)?U/1000:k[0]==='a'?.001:/^[tekh]/.test(k)&&k!=='tw'?.01:.1;
const cache:Record<string,any>={};
/** one clip, decoded once */
const clip=(name:string)=>{if(cache[name])return cache[name];const m=DB.moves[name];if(!m)throw new Error(`bodymove: no move "${name}". There are: ${Object.keys(DB.moves).join(' ')}`);
 const c:Record<string,number[]>={},mean:Ch={};COLS.forEach((k,i)=>{const s=unit(k);let v=0;c[k]=m.d[i].map((d:number)=>(v+=d)*s);mean[k]=c[k].reduce((a,b)=>a+b,0)/c[k].length});return cache[name]={...m,c,mean,dur:(m.loop?m.n:m.n-1)/30,cyc:m.cycle.map((v:number)=>v*U)}};
export const moves=():string[]=>Object.keys(DB.moves);
/** contacts in figure units: which foot or hand, from-to in seconds of the clip, place [forward, up, left] */
export const feetOf=(name:string,what:'feet'|'hands'='feet')=>clip(name)[what].map((a:any[])=>({s:a[0],from:a[1],to:a[2],at:[a[3]*U,a[4]*U,a[5]*U]})) as {s:'l'|'r',from:number,to:number,at:V}[];
export const lengthOf=(name:string)=>{const m=clip(name);return {dur:m.dur as number,loop:m.loop as boolean,cycle:m.cyc as V}};
const MIR=/^(x|Y|tw|si|[aft][lr]x|h[fu]x)$/,swap=(k:string)=>k.replace(/^([aftke])([lr])/,(_:string,a:string,b:string)=>a+(b==='l'?'r':'l'));
const sample=(name:string,u:number,mirror?:boolean)=>{const m=clip(name),n=m.loop?Math.floor(u/m.dur):0,f=m.loop?(u-n*m.dur)*30:cl(u*30,0,m.n-1),i=Math.min(m.n-1,Math.floor(f)),w=f-i,j=i+1<m.n?i+1:m.loop?0:i,wrap=m.loop&&i+1>=m.n,r:Ch={};
 const off=(k:string)=>!isLen(k)?0:k.endsWith('z')?m.cyc[0]:k.endsWith('x')?m.cyc[1]:m.cyc[2]||0;
 for(const k of COLS){const o=off(k);r[k]=lp(m.c[k][i],m.c[k][j]+(wrap?o:0),w)+(k.endsWith('y')?0:n*o)}
 let o:Ch=r;if(mirror){o={};for(const k of COLS)o[swap(k)]=r[k]*(MIR.test(k)?-1:1)}return {o,rise:n*(m.cyc[2]||0),n,tt:m.loop?u-n*m.dur:cl(u,0,m.dur),m}};
// ---- vectors of Figure: x to the viewer's right when it looks at us (= the person's left), y down, z to where it looks
const add=(a:V,b:V,m=1)=>a.map((w,i)=>w+b[i]*m),dot=(a:V,b:V)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],len=(a:V)=>H(a[0],a[1],a[2]),uni=(a:V)=>{const m=len(a)||1;return a.map(w=>w/m)},crs=(a:V,b:V)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],ry=(v:V,a:number)=>[v[0]*C(a)+v[2]*S(a),v[1],-v[0]*S(a)+v[2]*C(a)];
const elbow=(T:V,ax:V,out:V,o:number)=>{const m=Math.min(len(T),119.6),n=uni(T),h0=crs(ax,n).map(v=>-v);let h=add(add(h0,out,cl(o,0,1.6)*(.35+.65*Math.min(1,len(h0)))),[0,1,0],.3);h=add(h,n,-dot(h,n));if(dot(h,h0)<0)h=add(h,h0,-dot(h,h0)/(dot(h0,h0)||1));h=uni(h);return add(n.map(v=>v*m/2),h,Math.sqrt(Math.max(0,3600-m*m/4)))};
/** hands that suit a move */
const HAND:Record<string,any>={run:{l:'fist',r:'fist'},start:{l:'fist',r:'fist'},stop:{l:'fist',r:'fist'},ladder:{l:'hold',r:'hold'},swing:{l:'hold',r:'hold'},carry:{l:'hold',r:'hold'},lift:{l:'hold',r:'hold'},pull:{l:'hold',r:'hold'},hammer:{l:'hold',r:'fist'},dig:{l:'hold',r:'hold'},stir:{l:'hold',r:'hold'},cheer:{l:'fist',r:'fist'},point:{l:'point',r:'open'},shiver:{l:'fist',r:'fist'},push:{l:'flat',r:'flat'},wash:{l:'open',r:'flat'},throw:{l:'open',r:'open'},wave:{l:'open',r:'wave'}};
export type MoveOpt={speed?:number,phase?:number,start?:number,from?:number,to?:number,yaw?:number,mirror?:boolean,mix?:any[],lean?:number,big?:number,hold?:number,depth?:boolean,dist?:number,age?:string,build?:string,profile?:number};
const one=(name:string,t0:number,q:MoveOpt)=>{
 let t=Math.max(0,t0-(q.start||0));if(q.hold)t=Math.floor(t*q.hold+1e-6)/q.hold;
 const M=clip(name);let u=t*(q.speed??1)+(q.phase||0)*M.dur+(q.from||0);if(q.to!==undefined)u=Math.min(u,q.to);
 const {o,rise,n,tt}=sample(name,u,q.mirror),big=q.big??1,cy=(q.yaw??80),A=cy*R,st=1+(big-1)*.6,b:Ch={};
 const Y=o.Y*R,tw=o.tw*R*Math.min(1.6,big),le=o.le*(1+(big-1)*.6)+(q.lean||0),si=o.si*big,hy=o.y;
 const X=o.x*st,Z=o.z*st,loc=(x:number,z:number)=>{const a=x-X,c=z-Z;return [a*C(Y)-c*S(Y),a*S(Y)+c*C(Y)]};
 let drop=0;const mm=M.mean;
 for(const s of ['l','r'] as const){const [x,z]=loc(o['f'+s+'x']*st,o['f'+s+'z']*st),y=M.steps?o['f'+s+'y']:o['f'+s+'y'];b['foot'+s+'x']=x/(q.build==='broad'?1.15:q.build==='round'?1.2:1);b['foot'+s+'z']=z;b['foot'+s+'y']=13-y;b['foot'+s+'p']=o['f'+s+'p'];b['kne'+s]=o['k'+s];
  const g=s==='l'?-1:1,hz=H(x-g*16.8*C(tw*.4),z+g*16.8*S(tw*.4)),dv=hy-y;if(big>1&&H(hz,dv)>120.6)drop=Math.max(drop,dv-Math.sqrt(Math.max(0,120.6*120.6-hz*hz)))}
 b.bodyx=0;b.bodyz=0;b.bodyy=-(hy-drop);b.bodyl=le;b.bodys=si;b.bodyt=tw/R;b.bodyyaw=o.Y;
 const ax=uni([C(tw),S(si*R),-S(tw)]),vw=(v:V)=>[v[0]*C(A)+v[2]*S(A),-v[1],-v[0]*S(A)+v[2]*C(A)];        // world (y up) -> picture (y down)
 for(const s of ['l','r'] as const){const g=s==='l'?-1:1,ms=q.mirror?(s==='l'?'r':'l'):s;let h=['x','y','z'].map((k,i)=>{const mv=mm['a'+ms+k]*(q.mirror&&i===0?-1:1);return mv+(o['a'+s+k]-mv)*big});const l=len(h);if(l>.985)h=h.map(v=>v*.985/l);
  ['x','y','z'].forEach((k,i)=>b['hand'+s+k]=h[i]*120);b['elb'+s]=o['e'+s];b['hand'+s+'w']=0;b['hand'+s+'on']=0;
  const T=ry(h.map(v=>v*120),tw),e=elbow(T,ax,ax.map(v=>v*g),o['e'+s]),fa=ry(add(T,e,-1),Y+A),an=Math.atan2(fa[1],fa[0]),th=vw([o['t'+s+'x'],o['t'+s+'y'],o['t'+s+'z']]),v=(th[0]*S(an)-th[1]*C(an))/.2/5;b['hand'+s+'f']=(v<0?-1:1)*Math.max(.5,Math.abs(Math.tanh(v*5)))}
 // head: roll in the picture, then nod, then turn
 const f=vw([o.hfx,o.hfy,o.hfz]),w=vw([o.hux,o.huy,o.huz]),ro=Math.atan2(w[0],-w[1])*cl(H(w[0],w[1])/.45),c=C(-ro),d=S(-ro),f1=[f[0]*c-f[1]*d,f[0]*d+f[1]*c,f[2]],up=-(w[0]*d+w[1]*c),pi=cl(Math.atan2(w[2],Math.max(.05,up)),-.5,.5),f2z=f1[2]*C(pi)+f1[1]*S(pi);
 const bw=wr(cy+o.Y+tw/R),pr=q.profile??72;let hy1=wr(Math.atan2(f1[0],f2z)/R);if(Math.abs(bw)<112){hy1=bw+wr(hy1-bw);const aa=Math.abs(hy1);if(aa>pr)hy1=Math.sign(hy1)*(pr+Math.min(12,(aa-pr)*.15))}          // a face never turns away while the body is seen from the side or the front
 
 b.heady=wr(hy1-cy-o.Y-tw/R);b.headq=pi/R*C(hy1*R)*.8-.12*le;b.headr=ro/R-.6*si;
 return {b,X,Z,Y,rise,n,tt,M,u,cy,A,st}};
export const moveAt=(name:string,t:number,q:MoveOpt={})=>{
 const a=one(name,t,q),k=q.age==='child'?.64:q.age==='old'?.94:1,b={...a.b};let X=a.X,Z=a.Z,rise=a.rise;const mx:any[]=q.mix?Array.isArray(q.mix[0])?q.mix:[q.mix]:[];let pure=1;
 for(const [n2,w0,o2] of mx){const w=cl(w0);if(w<=0)continue;const c=one(n2,t,{...q,mix:undefined,phase:0,from:0,to:undefined,start:q.start,...o2});for(const j of Object.keys(b))b[j]=j==='bodyyaw'||j==='heady'?b[j]+wr(c.b[j]-b[j])*w:lp(b[j],c.b[j],w);X=lp(X,c.X,w);Z=lp(Z,c.Z,w);rise=lp(rise,c.rise,w);pure*=1-w}
 const side=Math.abs(S(a.A))>.75,dep=q.depth??!side,F=q.dist||1500,zz=(-X*S(a.A)+Z*C(a.A))*k,s=dep?F/Math.max(200,F-zz):1,x=(X*C(a.A)+Z*S(a.A))*k*s,y=-rise*k*s+(dep?190*k*(s-1):0),FF=dep?Math.max(200,F-zz):F;
 const pt=(p:V):V=>{const wx=(p[2]*a.st-X)*k,wz=(p[0]*a.st-Z)*k,gx=wx*C(a.A)+wz*S(a.A),gz=-wx*S(a.A)+wz*C(a.A),j=FF/Math.max(80,FF-gz),yy=-(p[1]-rise)*k,cy=-190*k;return [gx*j,(yy-cy)*j+cy,gz]};
 const reach:any={},hands:any={...(HAND[name]||{l:'open',r:'open'})};if(q.mirror){const l=hands.l;hands.l=hands.r;hands.r=l}
 if(pure>.98&&side)for(const [s0,f,e,...p] of a.M.hands){const s=q.mirror?(s0==='l'?'r':'l'):s0,w=a.M.loop&&f<=0&&e>=a.M.dur?1:cl(Math.min((a.tt-f)/.13+1,(e-a.tt)/.13+1));if(w>0&&w>=(b['hand'+s+'on']||0)){const w2=w*w*(3-2*w),c=a.M.cyc;reach[s]=pt([p[0]*U+a.n*c[0],p[1]*U+a.n*(c[2]||0),(p[2]*U+a.n*c[1])*(q.mirror?-1:1)]);b['hand'+s+'on']=w2}}
 return {fig:{body:b,view:[a.cy,0,FF],pose:'stand',hands,breath:.6,...(reach.l||reach.r?{reach}:{})} as any,x,y,s,pt,dur:a.M.dur as number,u:a.tt as number,round:a.n as number,k}};
/** joints of the recorded body for a drawing of its own that is no Figure: figure units, x to the right, y down (0 = floor), z toward the viewer.
 * J.l / J.r = {sh el ha hip kn an heel toe}, J.sc neck between the shoulders, J.nb root of the neck, J.hd middle of the head, J.pel pelvis; J.v = [x,z] speed a second.
 * The person stays in place and the ground runs backward with J.v (go=true: travels). Feet that stand move exactly with the ground. */
export const jointsOf=(name:string,t:number,q:MoveOpt&{go?:boolean}={})=>{const o={...q,depth:false},y=q.yaw??80,m=moveAt(name,t,{...o,yaw:y}),w=moveAt(name,t,{...o,yaw:y+90}),FF=1e5,g:any=rig({id:'j',t:0,breath:0,blinks:[],...m.fig,reach:undefined,view:[y,0,FF],age:q.age,build:q.build}),L=lengthOf(name),sp=q.speed??1,tt=Math.max(0,t-(q.start||0)),st=1+((q.big??1)-1)*.6,v=L.loop?[(L.cycle[0]*S(y*R)+L.cycle[1]*C(y*R))*st*sp/L.dur*m.k,(L.cycle[0]*C(y*R)-L.cycle[1]*S(y*R))*st*sp/L.dur*m.k]:[0,0],T=q.go?0:tt,dx=m.x-v[0]*T,dz=w.x-v[1]*T,P=(a:V):V=>[a[0]+dx,a[1]+m.y,FF*(1-1/a[2])+dz],side=(s:'l'|'r')=>{const a=g.A[s],b=g.G[s];return {sh:P(a.a),el:P(a.e),ha:P(a.b),hip:P(b.a),kn:P(b.e),an:P(b.b),heel:P(b.heel),toe:P(b.tip)}};
 return {l:side('l'),r:side('r'),sc:P(g.sc),nb:P(g.nb),hd:P(g.Hd),pel:P(g.hip),v,m,yaw:g.yaw as number,ht:g.ht as number,u:m.u,dur:m.dur}};
/** where the figure stands in the picture */
export const at=(m:{x:number,y:number,s:number},x=0,y=0,k=1)=>`translate(${x+m.x*k},${y+m.y*k}) scale(${m.s*k})`;
/** a person who moves as recorded. shadow = colour of the shadow on the floor; go={false}: stays in place (treadmill) */
export const Moved=({name,t=0,x=0,y=0,k=1,speed,phase,start,from,to,yaw,mirror,mix,lean,big,hold,depth,dist,profile,still,shadow,shadowo=.4,flip,...p}:any)=>{const m=moveAt(name,t,{speed,phase,start,from,to,yaw,mirror,mix,lean,big,hold,depth,dist,profile,age:p.age,build:p.build}),q={t,...m.fig,...p,hands:{...m.fig.hands,...p.hands},body:{...m.fig.body,...p.body},...(m.fig.reach||p.reach?{reach:{...m.fig.reach,...p.reach}}:{}),flip};if(p.reach)for(const s of ['l','r'])if(p.reach[s])q.body['hand'+s+'on']=p.grip?.[s]??1;
 return <g transform={at({x:still?0:flip?-m.x:m.x,y:still?0:m.y,s:still?1:m.s},x,y,k)}>{shadow&&<Ground p={q} c={shadow} o={shadowo}/>}<Figure {...q}/></g>};
