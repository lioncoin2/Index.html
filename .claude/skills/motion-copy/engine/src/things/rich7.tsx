/* Look "rich" (guide/ORIGINALS.md, "Three looks"): every piece of the `night` drawing, in the colours of `bright`. */
import React from 'react';
import {Full,R,Say,go,mix} from './kit';
import {soft} from './parts';
import {step,life,blinks} from './act';
type V=number[];
const S=Math.sin,C=Math.cos,D2=Math.PI/180,N=(n:number)=>Array.from({length:Math.max(0,n)},(_,i)=>i),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,sl=(v:string)=>`url(#${v})`,f1=(v:number)=>v.toFixed(1),RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const};
const line=(P:V[])=>P.length<2?'':'M'+P.map(p=>f1(p[0])+','+f1(p[1])).join('L'),poly=(P:V[])=>P.length<3?'':line(P)+'Z',sf=(P:V[],shut=false)=>soft(P.map(p=>[p[0],p[1]]),shut);
const hue=(c:string[],k:number)=>{const u=cl(k)*(c.length-1),i=Math.min(c.length-2,Math.floor(u));return mix(c[i],c[i+1],u-i)};
/** corners cut round */
const rp=(P:V[],r=16)=>P.map((p,i)=>{const n=P.length,a=P[(i+n-1)%n],b=P[(i+1)%n],la=Math.hypot(a[0]-p[0],a[1]-p[1])||1,lb=Math.hypot(b[0]-p[0],b[1]-p[1])||1,m=Math.min(r,la*.48,lb*.48);return `${i?'L':'M'}${f1(p[0]+(a[0]-p[0])/la*m)},${f1(p[1]+(a[1]-p[1])/la*m)}Q${f1(p[0])},${f1(p[1])} ${f1(p[0]+(b[0]-p[0])/lb*m)},${f1(p[1]+(b[1]-p[1])/lb*m)}`}).join('')+'Z';
/** a limb, crack or lash through points [x,y,width]: its width changes along the way */
const taper=(P:V[]):V[]=>{const n=P.length,L:V[]=[],Q:V[]=[];P.forEach((p,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(n-1,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,x=-(b[1]-a[1])/m*p[2]/2,y=(b[0]-a[0])/m*p[2]/2;L.push([p[0]+x,p[1]+y]);Q.unshift([p[0]-x,p[1]-y])});return [...L,...Q]};

/** THE ROUND HALL, centre 0,0, radius RR, seen by an eye at E that is turned (yaw), looks up (pitch) and is tilted (roll); degrees. Angles a on the wall in degrees against the clock.
 * p = place on the picture [x, y, px of a metre]; pl = a flat piece of the room, cut where it passes the eye; at = on the wall; on = on a gate's plane: s to the LEFT, y up, d into the hall
 * fan = light through a gap at the foot of the wall: directions f0..f1 against the wall's normal (minus = along the wall to the left), floor piece and the piece that climbs the wall */
const hall=(RR:number,E:V,yaw:number,pitch:number,roll:number,f:number,ox:number,oy:number)=>{
 const cy=C(yaw*D2),sy=S(yaw*D2),cp=C(pitch*D2),sp=S(pitch*D2),cr=C(roll*D2),sr=S(roll*D2),
 v=(x:number,y:number,z:number):V=>{const a=x-E[0],h=y-E[1],b=z-E[2],Z=a*sy+b*cy;return [a*cy-b*sy,h*cp-Z*sp,Z*cp+h*sp]},
 pr=(c:V):V=>{const q=Math.max(.12,c[2]),a=f*c[0]/q,b=-f*c[1]/q;return [ox+a*cr-b*sr,oy+a*sr+b*cr,f/q]},
 p=(x:number,y:number,z:number)=>pr(v(x,y,z)),
 pl=(P:V[]):V[]=>{const c=P.map(q=>v(q[0],q[1],q[2])),o:V[]=[],m=.3;c.forEach((a,i)=>{const b=c[(i+1)%c.length];if(a[2]>m)o.push(a);if((a[2]>m)!==(b[2]>m)){const k=(m-a[2])/(b[2]-a[2]);o.push([lp(a[0],b[0],k),lp(a[1],b[1],k),m])}});return o.map(pr)},
 at3=(a:number,y:number,r=RR):V=>[C(a*D2)*r,y,S(a*D2)*r],at=(a:number,y:number,r=RR)=>{const q=at3(a,y,r);return p(q[0],q[1],q[2])},
 on3=(a:number,s:number,y:number,d=0):V=>{const c=C(a*D2),e=S(a*D2);return [c*(RR-d)-e*s,y,e*(RR-d)+c*s]},on=(a:number,s:number,y:number,d=0)=>{const q=on3(a,s,y,d);return p(q[0],q[1],q[2])},
 hit=(M:V,th:number)=>{const x=C(th),z=S(th),b=M[0]*x+M[2]*z,k=-b+Math.sqrt(Math.max(0,b*b-(M[0]**2+M[2]**2-RR*RR)));return [M[0]+x*k,M[2]+z*k]},
 ring=(a0:number,a1:number,y0:number,y1:number,r=RR)=>{const n=Math.ceil(Math.abs(a1-a0)/4)+1,q=N(n).map(i=>lp(a0,a1,i/(n-1)));return pl([...q.map(a=>at3(a,y0,r)),...q.reverse().map(a=>at3(a,y1,r))])},
 fan=(a:number,f0:number,f1:number,w=.05,top=6,top1=top,s=0)=>{const n=Math.ceil(Math.abs(f1-f0)/3)+2,A=on3(a,s+w,0),B=on3(a,s-w,0),q=N(n).map(i=>{const k=i/(n-1),A0=A.map((g,j)=>lp(g,B[j],k)),h=hit(A0,(a+180+lp(f0,f1,k))*D2);return [h[0],h[1],lp(top,top1,k)]});return {floor:pl([A,...q.map(g=>[g[0],0,g[1]]),B]),wall:q.slice(1).map((g,i)=>{const o=q[i];return poly(pl([[o[0],0,o[1]],[g[0],0,g[1]],[g[0],g[2],g[1]],[o[0],o[2],o[1]]]))}).join('')}};
 return {p,pl,at,at3,on,on3,ring,fan}};

/** SMALL RESEARCHER, turned to the right, about 175 units high round the foot 0,0 (y up). Gives named flat pieces, so that body and cast shadow are the same form. who 0-7: build, hair, clothes; up 0..1 = raises a hand; lean in degrees */
export const folk=(who:number,up=0,lean=0,t=0):Record<string,V[]>=>{const [h,w,long]=[[1,1,0],[.94,.95,1],[1.05,1.08,0],[.9,1.12,0],[1.02,.88,1],[.97,1.02,0],[1.08,.92,0],[.92,.98,1]][who%8],a=lean*D2,b=.6*life(t,who*3),T=(P:V[]):V[]=>P.map(([x,y])=>{const X=x*w,Y=y*h,q=cl(y/150)**1.4;return [X+S(a)*Y*q+b*q,Y*lp(1,C(a),q)]}),k=up,hx=lp(26,34,k),hy=lp(74,196,k),ex=lp(27,33,k),ey=lp(103,152,k),st=[4,0,7,2,-2,5,0,3][who%8];
 return {far:T([[2,0],[24+st,0],[27+st,5],[14+st,10],[13+st,44],[17,86],[-4,86],[0,44]]),near:T([[-20-st,0],[1-st,0],[4-st,5],[-7-st,10],[-5-st*.4,46],[6,88],[-21,88],[-19-st*.3,44]]),
 back:T(taper([[-10,136,13],[-19,112,14],[-19+3*k,88,11],[-12,68,8]])),
 coat:T(long?[[-10,143],[-20,130],[-20,96],[-36,40],[-26,34],[4,37],[29,33],[22,90],[21,126],[11,143]]:[[-10,143],[-21,130],[-23,96],[-27,62],[-22,58],[-3,64],[24,60],[23,96],[22,128],[11,143]]),
 lap:T([[3,143],[11,143],[21,128],[24,96],[24,long?36:61],[9,long?37:63],[12,96],[4,118]]),
 head:T([[-9,142],[-13,154],[-12,168],[-3,176],[8,175],[13,167],[13,162],[19,156],[14,154],[14,147],[7,142]]),
 cheek:T([[9,176],[13,167],[13,162],[19,156],[14,154],[14,147],[7,142],[4,150],[9,158],[5,166]]),
 hair:T([[[-11,150],[-20,160],[-17,176],[-4,186],[12,182],[16,172],[4,170],[-2,162],[-8,162]],[[-10,146],[-24,142],[-24,164],[-14,184],[4,187],[15,177],[15,170],[2,170],[-4,158]],[[-13,158],[-15,172],[-9,170],[-8,160]],[[-9,152],[-17,158],[-28,164],[-34,174],[-26,182],[-16,178],[-8,185],[8,184],[15,173],[2,170],[-4,160]],[[-9,140],[-22,112],[-30,116],[-22,150],[-18,176],[-4,187],[10,183],[16,172],[3,171],[-3,160]],[[-12,150],[-22,154],[-26,168],[-20,182],[-6,192],[10,190],[20,180],[17,169],[4,171],[-4,160]],[[-13,158],[-17,174],[-6,184],[18,186],[28,178],[14,174],[0,172],[-7,162]],[[-10,152],[-18,162],[-14,178],[2,184],[13,178],[4,170],[-4,164]]][who%8]),
 beard:who%8===2?T([[-5,156],[6,154],[14,156],[15,146],[8,134],[-3,140]]):[],
 arm:T(taper([[9,134,14],[ex,ey,16-3*k],[lp(ex,hx,.55),lp(ey,hy,.55),12],[hx,hy,8]])),
 eye:T([[8.4,166],[11.4,166.500],[11,161],[8.600,161]]),
 hand:T(k>.5?[[hx-4,hy-6],[hx-8,hy+3],[hx-13,hy+10],[hx-8,hy+12],[hx-5,hy+8],[hx-5,hy+20],[hx+1,hy+23],[hx+7,hy+19],[hx+8,hy+5],[hx+5,hy-5]]:[[hx-5,hy-6*(1-2*k)],[hx-6,hy+7*(2*k-1)],[hx+1,hy+14*(2*k-1)],[hx+7,hy+8*(2*k-1)],[hx+5,hy-4*(2*k-1)]])}};
const FORM=['far','back','near','coat','head','hair','beard','arm','hand'];
/** one of them on the picture. at = [x,y,px of a metre]; f = -1 looks left; c = colours by name, lap and cheek = where the light hits */
export const Folk=({id,who,up=0,lean=0,t=0,at,f=1,rot=0,c}:any)=>{const P=folk(who,up,lean,t),k=at[2]/100,d=(n:string,r=2)=>P[n].length?rp(P[n].map(([x,y])=>[x,-y]),r):'',F=(n:string,q:string,r=3)=>P[n].length?<path d={d(n,r)} fill={q}/>:null;return <g transform={`translate(${f1(at[0])},${f1(at[1])}) rotate(${rot}) scale(${(k*f).toFixed(4)},${k.toFixed(4)})`}>{F('back',c.coat2)}{F('far',c.leg2||c.leg)}{F('near',c.leg)}{F('coat',c.coat,5)}{c.lap&&F('lap',c.lap,4)}{F('head',c.skin,5)}{c.cheek&&F('cheek',c.cheek,3)}{c.cheek&&F('eye',c.leg,1)}{F('beard',c.hair,6)}{F('hair',c.hair,7)}{F('arm',c.arm||c.coat,5)}{F('hand',c.cheek||c.skin,4)}</g>};
/** the same person as a hard shadow on the floor: foot x,z in the room, sun = where the light stands [x,z], long = metres of shadow for a metre of body */
const cast=(H:any,who:number,x:number,z:number,sun:V,long:number,up=0,lean=0,t=0)=>{const m=Math.hypot(x-sun[0],z-sun[1])||1,n=[(x-sun[0])/m,(z-sun[1])/m],P=folk(who,up,lean,t);return FORM.map(k=>{const q:V[]=H.pl(P[k].map(([u,v])=>[x-n[1]*u*.011+n[0]*v*.01*long,0,z+n[0]*u*.011+n[1]*v*.01*long])),A=q.reduce((m,a,i)=>{const b=q[(i+1)%q.length];return m+a[0]*b[1]-b[0]*a[1]},0);return poly(A<0?q.reverse():q)}).join('')};

/* ---------------------------------------------------------------- r_doors */
/** head and shoulders in an oval frame; looks to the right when something knocks there */
/** head and shoulders in an oval frame; looks to the right when something knocks there */
const GR={w:'#ccffa4',l:'#7cffa8',b:'#1ce08c',s:'#0c948c',d:'#0c5490',k:'#0a0436',k2:'#180a5c'};
export const FaceMedal=({i,see,wide,c}:any)=>{const h=i%4;return <g><ellipse rx={36} ry={42} fill={c[2]}/><ellipse rx={29} ry={35} fill={c[0]}/><path d="M-22,24C-20,6 20,6 22,24C14,36 -14,36 -22,24Z" fill={c[2]}/><path d="M-15,-4C-16,-22 16,-22 15,-4C15,10 8,14 0,14C-8,14 -15,10 -15,-4Z" fill={c[1]}/><path d={['M-17,-4C-20,-28 20,-28 17,-6C8,-14 -4,-12 -17,-4Z','M-16,-8C-14,-24 14,-24 16,-8L10,-12H-10ZM-8,-24a8,8 0 1 0 16,0a8,8 0 1 0 -16,0Z','M-19,10C-24,-26 24,-26 19,10L13,-8C4,-12 -4,-12 -13,-8Z','M-14,-14L-18,-30L-6,-22L0,-34L6,-22L18,-30L14,-14Z'][h]} fill={c[2]}/><g transform={`translate(${f1(5*see)},0)`} fill={GR.k}><ellipse cx={-5} cy={-2} rx={2.4} ry={2.6+1.6*wide}/><ellipse cx={6} cy={-2} rx={2.4} ry={2.6+1.6*wide}/></g>{wide>.3?<ellipse cx={2+4*see} cy={8} rx={2.4} ry={3*wide} fill={GR.k}/>:<path d={`M${-3+4*see},7h7`} {...RD} stroke={GR.k} strokeWidth={2}/>}</g>};
export const RED={k:'#4a24bc',k1:'#b430b8',k2:'#2430a4',k3:'#3454d8',k4:'#4c84fc',fl:'#5434cc',wine:'#d01c78',red:'#ff2c58',hot:'#ff6a3a',sun:'#ffcc4c',heart:'#fff2b4',leaf:'#3a28b4',leaf2:'#3020a0'};
/** a soft tube through points [x,y,width]: long curve, round ends, closed form */
export const tube=(P:V[],n=5)=>{const Q:V[]=[];P.forEach((p,i)=>{const a=P[Math.max(0,i-1)],b=P[i+1],c=P[Math.min(P.length-1,i+2)];if(!b)return;for(let j=0;j<n;j++){const k=j/n,h=(u:number)=>.5*(2*p[u]+(b[u]-a[u])*k+(2*a[u]-5*p[u]+4*b[u]-c[u])*k*k+(3*p[u]-a[u]-3*b[u]+c[u])*k*k*k);Q.push([h(0),h(1),Math.max(.5,h(2))])}});Q.push(P[P.length-1]);
 const m=Q.length,s=taper(Q),L=s.slice(0,m),B=s.slice(m),cap=(p:V,q:V,o:V)=>{const a=Math.atan2(q[1]-p[1],q[0]-p[0]),r=p[2]/2,d=Math.atan2(p[1]-o[1],p[0]-o[0]),g=C(a+Math.PI/2-d)>0?1:-1;return N(7).map(j=>{const e=a+g*Math.PI*(j+1)/8;return [p[0]+C(e)*r,p[1]+S(e)*r]})};
 return poly([...L,...cap(Q[m-1],L[m-1],Q[m-2]),...B,...cap(Q[0],B[m-1],Q[1])])};
export const capsule=(x:number,y:number,w:number,h:number,q=.5)=>{const r=Math.min(w,h)*q;return `M${f1(x+r)},${f1(y)}H${f1(x+w-r)}Q${f1(x+w)},${f1(y)} ${f1(x+w)},${f1(y+r)}V${f1(y+h-r)}Q${f1(x+w)},${f1(y+h)} ${f1(x+w-r)},${f1(y+h)}H${f1(x+r)}Q${f1(x)},${f1(y+h)} ${f1(x)},${f1(y+h-r)}V${f1(y+r)}Q${f1(x)},${f1(y)} ${f1(x+r)},${f1(y)}Z`};
/** nine quiet doors, foot in the middle 0,0, about 60 wide and 150 high: all round, each its own form */
export const DOOR=['M-30,0V-112C-30,-154 30,-154 30,-112V0Z','M-25,0V-128C-25,-164 25,-164 25,-128V0Z','M-32,0C-36,-40 -34,-140 0,-142C34,-140 36,-40 32,0Z','M-31,0V-122C-31,-142 -23,-146 -10,-146H10C23,-146 31,-142 31,-122V0Z','M-27,0C-32,-30 -37,-62 -35,-96C-32,-150 32,-150 35,-96C37,-62 32,-30 27,0Z','M-28,0V-118C-42,-136 -20,-156 -9,-146C-5,-160 5,-160 9,-146C20,-156 42,-136 28,-118V0Z','M-30,0V-100C-30,-120 -20,-126 -17,-138C-13,-158 13,-158 17,-138C20,-126 30,-120 30,-100V0Z','M-26,0V-126C-26,-162 26,-162 26,-126V0Z','M-33,0V-106C-33,-150 33,-150 33,-106V0Z'];
export const LEAF=['#3c8cff','#ff74c0','#8c68ff','#1cc8d4','#ff7c84','#5c78ff','#30c890','#b46cf4','#34b4ff'];
/** a small sign of a good future, about 34 across round 0,0 */
export const GoodSign=({i,t}:any)=>{const y='#f2b440',p='#ff8a9c',m='#54d0a0',w='#e8d8ff',q=life(t,i*2);return <g transform={`rotate(${f1(5*q)})`}>{i===0?<><path d="M-17,1C-13,-8 -5,-15 0,-18C5,-15 13,-8 17,1Z" fill={p}/><path d="M-12,-1H12V11Q12,15 8,15H-8Q-12,15 -12,11Z" fill={y}/><path d="M-4,15V7A4,4 0 0 1 4,7V15Z" fill="#7a3a6c"/></>
 :i===1?<>{N(8).map(j=><circle key={j} cx={15*C(j*.785+.1*t)} cy={15*S(j*.785+.1*t)} r={3.6} fill={y}/>)}<circle r={9.5} fill={y}/></>
 :i===2?<><path d="M-2,16C-3,6 -2,0 0,-4L3,-3C2,4 2,8 3,16Z" fill={m}/><path d="M0,-1C-4,-16 -16,-15 -18,-12C-17,-2 -8,3 0,-1Z" fill={m}/><path d="M1,4C4,-9 15,-9 18,-6C17,3 9,8 1,4Z" fill="#8ce06c"/></>
 :i===3?<path d="M0,16C-10,9 -18,2 -18,-6C-18,-17 -4,-18 0,-8C4,-18 18,-17 18,-6C18,2 10,9 0,16Z" fill={p}/>
 :i===4?<><path d="M-3.5,17V0H3.5V17Z" fill="#a8603c"/><circle cx={-8} cy={-2} r={8.5} fill={m}/><circle cx={8} cy={-2} r={8.5} fill={m}/><circle cy={-10} r={9.5} fill={m}/></>
 :i===5?<><circle r={16} fill={y}/><circle cx={-5.5} cy={-4} r={2.6} fill="#5c2468"/><circle cx={5.5} cy={-4} r={2.6} fill="#5c2468"/><path d="M-8,4Q0,12 8,4" {...RD} stroke="#5c2468" strokeWidth={3}/></>
 :i===6?<path d="M0,-13L3.8,-5L12.4,-4L6,2L7.7,10.6L0,6.4L-7.7,10.6L-6,2L-12.4,-4L-3.8,-5Z" fill={y} stroke={y} strokeWidth={7} strokeLinejoin="round"/>
 :i===7?<><path d="M0,8Q-4,13 1,19" {...RD} stroke={w} strokeWidth={2.6}/><path d="M0,9C-10,5 -13,-3 -13,-7C-13,-22 13,-22 13,-7C13,-3 10,5 0,9Z" fill={p}/></>
 :<>{N(5).map(j=><circle key={j} cx={9.5*S(j*1.2566)} cy={-9.5*C(j*1.2566)} r={7} fill={w}/>)}<circle r={6} fill={y}/></>}</g>};
/** RESEARCHER seen half from behind, looks to the right and up; 0,0 = root of the neck, runs out of the picture below. up 0..1 raises the arm; o 0..1 = mouth open, eyes wide; flat = one colour (for the bright rim) */
const HEADS=[
 {skin:'#f08a5c',sh:'#d8506c',hair:'#a82078',coat:'#3c84f4',cs:'#3450d0',col:'#8cc0ff'},
 {skin:'#c46c44',sh:'#a03c64',hair:'#3434b0',coat:'#1cb498',cs:'#1484a0',col:'#6ce8b8'},
 {skin:'#f49a70',sh:'#dc587c',hair:'#10a4b8',coat:'#c458e8',cs:'#8c3cd0',col:'#f0a4ff'}];
export const Seer=({who,up=0,o=0,t=0,flat='',nod=0,shut=0}:any)=>{const c=HEADS[who],F=(q:string)=>flat||q,a1=lp(98,236,up)*D2,a2=lp(82,274+4*life(t,who+7,1.6),up)*D2,sx=-66,sy=52,/* half way it comes towards us, so it is short */near=.12+.88*Math.min(1,Math.abs(2*cl(up,0,1.05)-1)**1.3),ex=sx+C(a1)*80*near,ey=sy+S(a1)*80,hx=ex+C(a2)*104*near,hy=ey+S(a2)*104,ha=a2/D2+90;
 return <g><path d="M-112,330C-114,150 -112,62 -62,30C-40,14 -26,8 -18,-16H28C32,8 46,16 62,28C104,58 110,150 110,330Z" fill={F(c.coat)}/>
  {!flat&&<><path d="M-112,330C-114,150 -112,62 -62,30C-76,90 -66,200 -24,330Z" fill={c.cs}/></>}
  <path d={tube([[2,-18,44],[4,12,46]])} fill={F(c.sh)}/>
  <path d={tube([[-44,24,24],[-8,34,28],[30,30,28],[56,18,22]])} fill={F(c.col)}/>
  <g transform={`translate(4,-2) rotate(${f1(-7+nod)})`}>
   <circle cx={8} cy={-62} r={59} fill={F(c.skin)}/><circle cx={68} cy={-56} r={8.5} fill={F(c.skin)}/>
   {!flat&&<><path d="M-10,-6C20,6 56,-8 66,-44C52,-18 20,-14 -14,-20Z" fill={c.sh}/>
    <ellipse cx={25} cy={-36} rx={11} ry={8.5} fill="#f0506c"/>
    <ellipse cx={34} cy={-65} rx={12.5+1.5*o} ry={(16.5+3*o)*(1-shut*.8)} fill={shut>.6?c.skin:'#fff6e4'}/><ellipse cx={60} cy={-66} rx={6} ry={(14.5+3*o)*(1-shut*.8)} fill={shut>.6?c.skin:'#fff6e4'}/>
    {shut>.6?<path d={tube([[23,-63,5],[35,-59,6],[47,-63,5]])+tube([[56,-62,4],[61,-60,5],[66,-63,4]])} fill="#1a0a48"/>:<><ellipse cx={38.5} cy={-67} rx={7.4} ry={10.5*(1-.7*shut)} fill="#1a0a48"/><ellipse cx={62} cy={-68} rx={3.6} ry={9*(1-.7*shut)} fill="#1a0a48"/><circle cx={41} cy={-71.5} r={3.2} fill="#ffffff"/></>}
    <path d={tube([[24,-91-5*o,7],[34,-95-6*o,8],[44,-91-5*o,7]])} fill={c.hair}/>
    <ellipse cx={46-3*o} cy={-25+o} rx={6+1.5*o} ry={2.8+7*o} fill="#5c0c3c"/></>}
   {who===0?<><circle cx={-30} cy={-128} r={29} fill={F(c.hair)}/><path d="M44,-108C10,-134 -56,-122 -60,-66C-62,-32 -44,-8 -20,-4C-8,-10 -10,-30 -8,-44C-4,-70 16,-86 44,-108Z" fill={F(c.hair)}/>{!flat&&<path d={tube([[-44,-104,9],[-28,-112,12],[-14,-114,9]])} fill="#ffc040"/>}</>
   :who===1?<path d="M56,-100C52,-128 26,-124 20,-128C4,-142 -18,-132 -24,-124C-46,-124 -58,-104 -54,-92C-68,-76 -60,-54 -54,-48C-56,-28 -40,-14 -26,-12C-10,-14 -12,-34 -8,-48C-2,-66 10,-84 26,-90C38,-86 54,-88 56,-100Z" fill={F(c.hair)}/>
   :<path d="M54,-104C24,-140 -58,-128 -64,-62C-70,-18 -84,12 -58,20C-30,30 -4,18 -4,-10C-6,-28 -12,-36 -8,-48C2,-74 26,-88 54,-104Z" fill={F(c.hair)}/>}
   {!flat&&<path d={who===1?tube([[-38,-94,9],[-24,-108,10]]):tube([[-44,-78,9],[-38,-96,11],[-22,-110,9]])} fill={mix(c.hair,'#ffffff',.2)}/>}
   <ellipse cx={-1} cy={-52} rx={13.5} ry={17} fill={F(c.skin)}/>{!flat&&<ellipse cx={1} cy={-50} rx={6.5} ry={9.5} fill={c.sh}/>}
   {who===1&&!flat&&<><path d="M10,-60L20,-64" {...RD} stroke="#ffc040" strokeWidth={5}/><circle cx={34} cy={-65} r={20} {...RD} stroke="#ffc040" strokeWidth={5}/></>}
  </g>
  {/* the arm: sleeve, cuff, mitten */}<path d={tube([[sx,sy,50],[lp(sx,ex,.5),lp(sy,ey,.5),48],[ex,ey,44],[lp(ex,hx,.45),lp(ey,hy,.45),41],[lp(ex,hx,.72),lp(ey,hy,.72),40]])} fill={F(c.coat)}/>
  <g transform={`translate(${f1(hx)},${f1(hy)}) rotate(${f1(ha)})`}><path d={tube([[-10,0,17],[-15,-22,16],[-17,-40,14]])+tube([[1,-2,18],[0,-28,17],[1,-48,15]])+tube([[11,0,17],[14,-20,16],[17,-38,14]])} fill={F(c.skin)}/><path d="M-15,16C-24,4 -22,-22 -4,-24C14,-26 23,-16 21,-2C20,8 16,12 14,16Z" fill={F(c.skin)}/><path d={tube([[12,8,17],[25,0,16],[33,-12,14]])} fill={F(c.skin)}/><path d={capsule(-22,10,43,17)} fill={F(c.col)}/></g></g>};
const doors=({l,t,id}:any)=>{const [q0=1.17,q3=2.63,ten=5.07,end=5.71]=l?.cues||[],dur=l?.dur||8.82,hits=[q0,q3,lp(q3,ten,.5),ten],
 kn=hits.reduce((m,k)=>{const u=t-k;return m+(u>0?Math.exp(-u*5.5)*Math.abs(S(u*19)):0)},0)*(1-cl(t-end)),jolt=hits.reduce((m,k)=>m+(t>k?1-Math.exp(-(t-k)*9):0),0)/4,open=step(t-end,4.4,.58),op=cl(open),br=.5+.5*S(t*2.5),
 /* first close to the nine, then back until the tenth stands over all, then slowly in to it */
 back=go(t,.35,q3-.35),z=lp(1.2,1,back),inn=.03*cl((t-q3)/3)+.12*go(t,end-.15,dur-end),
 cam=(q:number,px=1120,py=340)=>`translate(${px},${py}) scale(${(1+inn*q).toFixed(4)}) translate(${-px},${-py}) translate(640,360) scale(${(1+(z-1)*(1+.35*(q-1))).toFixed(4)}) translate(${f1(-lp(534,640,back))},${f1(-lp(345,360,back))})`,
 say=step(t-ten,9,.6),say2=step(t-q3,8,.62),say3=step(t-ten-.5,8,.6),
 X=[60,160,251,335,415,495,575,658,748],K=[1.2,1.1,1.03,.98,.96,.96,.99,1.04,1.1],
 W=148,HH=450,sp=HH-W,ar=(g:number)=>`M${-W-g},${g>0?4:0}V${-sp}C${-W-g},${-sp-(W+g)*1.33} ${W+g},${-sp-(W+g)*1.33} ${W+g},${-sp}V${g>0?4:0}Z`,
 /* leaf of the tenth: m -1 left, 1 right; u 0 hinge .. 1 free edge, y up; d = behind its face */
 th=(m:number)=>(open*(m<0?101:104)+3.2*kn+2.2*jolt*(1-op))*D2,w0=W-9,pt=(m:number,u:number,y:number,d=0):V=>{const a=th(m),x=m*(w0-w0*u*C(a)-d*S(a)*-1*0)-m*d*S(a)*-1,zz=w0*u*S(a)-d*C(a),k=1/(1-zz/950);return [x*k,-190+(190-y)*k]},
 free=(m:number,y:number)=>1-(.012+.17*jolt*Math.exp(-(((y-215-18*m)/88)**2))+.05*jolt*(1+S(y*.062+m))*.5),
 topY=(u:number)=>sp+Math.sqrt(Math.max(0,1-(1-u)**2))*(W-9),
 leaf=(m:number,d=0):V[]=>[pt(m,0,2,d),...N(12).map(j=>pt(m,1-C(j/11*Math.PI/2),topY(1-C(j/11*Math.PI/2)),d)),...N(17).map(j=>{const y=lp(topY(1)-8,2,j/16);return pt(m,free(m,y),y,d)})],
 edge=(m:number,D:number):V[]=>{const ys=N(17).map(j=>lp(topY(1)-8,2,j/16));return [...ys.map(y=>pt(m,free(m,y),y,0)),...ys.reverse().map(y=>pt(m,free(m,y),y,D))]},
 /* cracks: long soft curves from the seam, [leaf, blow, points u y width] */
 CR:[number,number,V[]][]=[[-1,0,[[1.03,238,34],[.8,262,20],[.6,254,14],[.36,286,6]]],[1,1,[[1.03,196,34],[.8,172,21],[.58,182,14],[.34,150,6]]],[-1,1,[[1.03,140,30],[.8,112,19],[.62,118,13],[.4,84,6]]],[1,2,[[1.03,292,30],[.78,322,19],[.6,318,13],[.36,350,6]]],[-1,2,[[.66,254,14],[.5,222,12],[.32,214,9],[.16,182,5]]],[1,3,[[.64,180,14],[.48,214,12],[.3,220,9],[.13,250,5]]],[-1,3,[[1.03,334,28],[.78,364,18],[.56,362,12],[.36,384,6]]],[1,3,[[1.03,104,28],[.76,76,18],[.55,80,12],[.32,50,6]]]],
 crack=(m:number,P:V[],k:number,f:number)=>{const g=go(t,k-.02,.16);return g<.05?'':tube(P.map(([u,y,w])=>{const q=pt(m,lp(P[0][0],u,g),lp(P[0][1],y,g));return [q[0],q[1],w*f*(1+.25*kn)]}),4)},
 glow=cl(.42+.1*br+.32*jolt+.35*kn+.5*op),TX=1000,TY=522,seen=op>.03,
 up=(i:number)=>step(t-q3-.05-.5*i,7.5,.62),gasp=go(t,end+.05,.3),
 floor='M-300,452C40,414 380,398 560,418C760,440 980,508 1600,700V1100H-300Z';
 return <Full><defs><linearGradient id={id+'w'} gradientUnits="userSpaceOnUse" x1={-60} y1={0} x2={1300} y2={60}><stop offset="0" stopColor="#8030d0"/><stop offset=".36" stopColor="#d030a4"/><stop offset=".62" stopColor="#a42cc0"/><stop offset=".85" stopColor="#6824bc"/><stop offset="1" stopColor="#5424b4"/></linearGradient><radialGradient id={id+'h'}><stop offset="0"  stopColor="#ff5448" stopOpacity=".95"/><stop offset=".45" stopColor="#ff3870" stopOpacity=".6"/><stop offset="1" stopColor="#f02c9c" stopOpacity="0"/></radialGradient><radialGradient id={id+'hf'}><stop offset="0" stopColor="#ff48a4" stopOpacity=".95"/><stop offset=".5" stopColor="#e83cc0" stopOpacity=".5"/><stop offset="1" stopColor="#b038e0" stopOpacity="0"/></radialGradient><radialGradient id={id+'s'}><stop offset="0" stopColor="#ffe08c" stopOpacity=".95"/><stop offset=".4" stopColor="#ff9a4c" stopOpacity=".6"/><stop offset="1" stopColor="#ff5a3c" stopOpacity="0"/></radialGradient></defs>
 <g transform={cam(1)}>
  <rect x={-300} y={-300} width={1900} height={1400} fill={sl(id+'w')}/>
  {/* the round wall, its broad ribs, the dome over it */}{N(8).map(i=>{const x=(X[i]+X[i+1])/2+2;return <path key={i} d={`M${x-7},470V170H${x+7}V470Z`} fill="#c848d4"/>})}
  {/* skirting board of the round wall */}<path d="M-300,434C40,396 380,380 560,400C680,414 800,440 960,484V506C800,462 680,436 560,422C380,402 40,418 -300,456Z" fill="#7c2cc4"/>
  <path d="M-300,-300H1600V-20C1200,130 1000,196 520,196C200,196 0,170 -300,96Z" fill={RED.k}/>
  {/* painted night on the dome: moon, stars, small clouds */}{N(16).map(i=>{const x=70+i*82+30*R('dx'+i),y=16+34*((i*7)%5)+12*R('dy'+i);return y>172-((x-520)/620)**2*60?null:<path key={i} transform={`translate(${f1(x)},${f1(y)}) scale(${(.5+.5*R('dz'+i)).toFixed(2)})`} d="M0,-11Q1.6,-1.6 11,0Q1.600,1.6 0,11Q-1.6,1.6 -11,0Q-1.6,-1.6 0,-11Z" fill="#8c74f4"/>})}
  <clipPath id={id+'dm'}><path d="M-300,-300H1600V-20C1200,130 1000,196 520,196C200,196 0,170 -300,96Z"/></clipPath><g clipPath={sl(id+'dm')}>{[[-60,60,150,-260],[250,300,330,-260],[640,620,640,-260],[930,900,1010,-260]].map((q,i)=><path key={i} d={tube([[q[0],[190,230,236,210][i],64],[q[1],0,50],[q[2],q[3],34]])} fill="#6434d8"/>)}</g><path d="M-300,96C0,170 200,196 520,196C1000,196 1200,130 1600,-20V8C1200,156 1000,218 520,218C200,218 0,192 -300,120Z" fill="#8c3cdc"/><path d="M-300,120C0,192 200,218 520,218C1000,218 1200,156 1600,8V14C1200,162 1000,225 520,225C200,225 0,199 -300,127Z" fill="#ff74d0"/>
  <circle cx={TX} cy={300} r={430} fill={sl(id+'h')} opacity={(.75*glow).toFixed(3)}/>
  {/* light of the tenth on the wall: clear steps */}<g transform={`translate(${TX},${TY}) skewY(3)`} fill="#ff4470">{[128,84].map((g,i)=><path key={g} d={ar(g+10*kn+7*life(t*1.5,i))} opacity={cl(.16+.26*glow).toFixed(3)}/>)}</g>
  {[[1229,246,0],[1229,350,1]].map(([x,y,i])=><g key={i} transform={`translate(${x},${y}) skewY(9) scale(.6)`}><FaceMedal i={i+1} see={-1} wide={cl(.3*jolt+op+kn*.6)} c={[['#5cc8e8','#ffd0a0','#2c58c8'],['#ffb84c','#f8a880','#b4349c']][i]}/></g>)}
  {/* nine quiet doors */}{N(9).map(i=>{const c=LEAF[i],g=(q:string,k:number)=>mix(q,mix('#4420a8','#8c1c94',op),k*.62+.16*op),x=X[i],y=431+14*((x-430)/400)**2-(x>430?0:4),k=K[i]*1.04;return <g key={i} transform={`translate(${x},${f1(y-1.5*kn)}) scale(${k})`}><path d={DOOR[i]} fill={g('#5c30cc',.1)} stroke={g('#5c30cc',.1)} strokeWidth={15} strokeLinejoin="round"/><clipPath id={id+'d'+i}><path d={DOOR[i]}/></clipPath><g clipPath={sl(id+'d'+i)}><path d={DOOR[i]} fill={g(c,.72)}/><path d={DOOR[i]} transform="translate(6,3)" fill={g(c,.2)}/><path d={capsule(-13,-54,32,40,.3)} fill={g(c,.42)}/></g><circle cx={2} cy={-92} r={23} fill={g(c,.62)}/><g transform="translate(2,-92)"><GoodSign i={i} t={t}/></g><circle cx={-18} cy={-62} r={4} fill="#ffc84c"/></g>})}
  {/* floor, with the light of the tenth lying on it */}<path d={floor} fill={RED.fl}/><clipPath id={id+'f'}><path d={floor}/></clipPath><g clipPath={sl(id+'f')}>{[0,1].map(i=><ellipse key={i} cx={560} cy={760} rx={620+300*i} ry={250+72*i} {...RD} stroke="#6c4ce4" strokeWidth={12}/>)}{N(15).map(i=>{const a=(200+i*10)*D2,c=C(a),q=S(a);return <path key={i} d={`M${f1(560+632*c)},${f1(760+255*q)}L${f1(560+908*c)},${f1(760+316*q)}`} {...RD} stroke="#6c4ce4" strokeWidth={5}/>})}
   <ellipse cx={TX-60} cy={600} rx={520} ry={210} fill={sl(id+'hf')} opacity={(.9*glow).toFixed(3)}/>
   <path d={`M${TX-22-40*jolt},${TY-6}L${TX+22+40*jolt},${TY-1}L${TX+150+150*jolt},900H${TX-420-220*jolt}Z`} fill="#ff68a8" opacity={((.22+.34*jolt+.3*kn)*(1-op)).toFixed(3)}/>
   {op>.02&&<g opacity={cl(op*1.2).toFixed(3)}><path d={`M${TX-W},${TY-14}C740,560 470,600 470,690C470,800 1290,820 1290,700C1290,620 1190,590 ${TX+W},${TY+12}Z`} fill={RED.red}/><path d={`M${TX-W+24},${TY-10}C800,570 640,610 640,690C640,780 1170,780 1180,690C1180,620 1160,590 ${TX+W-24},${TY+8}Z`} fill={RED.hot}/></g>}</g>
  {/* at the doorsteps: boots, a plant */}<g transform="translate(294,425)"><ellipse cx={3} cy={1} rx={19} ry={4} fill="#3c22a8"/>{[-9,5].map(v=><path key={v} d={rp([[v-5,-22],[v+5,-22],[v+5,-8],[v+12,-6],[v+12,1],[v-5,1]],4)} fill={v<0?'#f0a03c':'#ffc850'}/>)}</g><g transform="translate(536,425)"><ellipse cx={4} cy={1} rx={17} ry={4} fill="#3c22a8"/><path d={tube([[0,-16,4],[-5,-34,10],[-13,-46,3]])+tube([[1,-16,4],[7,-40,10],[12,-56,3]])} fill="#4ce098"/><path d={rp([[-12,-19],[12,-19],[8,1],[-8,1]],4)} fill="#ff8c5c"/></g>
  {/* THE TENTH */}<g transform={`translate(${TX},${TY}) skewY(3)`}>
   <path d={ar(44)} fill={RED.k2}/><path d={ar(33)} fill={RED.k4}/><path d={ar(20)} fill={RED.k3}/>{N(9).map(j=>{const a=Math.PI*(j/8),q=j===0||j===8;return q?null:<circle key={j} cx={-(W+27)*C(a)} cy={-sp-(W+27)*S(a)} r={5} fill={RED.k2}/>})}{[60,160,260].map(y=>[-1,1].map(m=><circle key={y*m} cx={m*(W+27)} cy={-y} r={5} fill={RED.k2}/>))}
   <path d={ar(9)} fill={mix(RED.red,RED.hot,glow)}/><path d={ar(0)} fill={mix(RED.hot,RED.sun,cl(glow*1.1))}/>
   <clipPath id={id+'o'}><path d={ar(0)}/></clipPath>{seen&&<g clipPath={sl(id+'o')}><Ruin id={id} t={t} k={op}/></g>}
   {t<end+.45&&<path d={ar(-3)} opacity={(1-go(t,end+.1,.35)).toFixed(3)} fill={mix(RED.hot,mix(RED.sun,RED.heart,.35),cl(glow*1.3))}/>}
   {/* its two thick leaves */}{[-1,1].map(m=>{const a=th(m),inner=C(a)<0,D=22,F=<path d={poly(leaf(m))} fill={inner?RED.leaf2:RED.leaf}/>,B=<path d={poly(leaf(m,D))} fill="#c8204c"/>,E=<path d={poly(edge(m,D))} fill={RED.sun}/>;return <g key={m}>{inner?<>{F}{E}{B}</>:<>{B}{E}{F}</>}{!inner&&<>
     {[.3,.62].map(u=><path key={'b'+u} d={tube(N(7).map(j=>{const q=pt(m,u,lp(8,topY(u)-8,j/6));return [q[0],q[1],5]}),3)} fill={RED.leaf2}/>)}
     {[120,322].map(y=><path key={y} d={tube([0,.25,.5,.7].map((u,j)=>{const q=pt(m,u,y);return [q[0],q[1],[34,28,25,30][j]]}))} fill={RED.k4}/>)}{[120,322].map(y=>[.14,.62].map(u=>{const q=pt(m,u,y);return <circle key={y+u} cx={q[0]} cy={q[1]} r={5} fill={RED.k2}/>}))}
     <clipPath id={id+'lf'+m}><path d={poly(leaf(m))}/></clipPath><g clipPath={sl(id+'lf'+m)}>{CR.filter(c=>c[0]===m).map((c,i)=><path key={'r'+i} d={crack(m,c[2],hits[c[1]],1)} fill={RED.red}/>)}{CR.filter(c=>c[0]===m).map((c,i)=><path key={i} d={crack(m,c[2],hits[c[1]],.56)} fill={mix(RED.sun,RED.heart,.35)}/>)}</g></>}</g>})}
   {/* round pieces it loses when it bursts */}{t>end&&N(9).map(i=>{const u=(t-end)/(1.05+.35*R('pc'+i)),vx=lp(-360,190,(i+.5)/9)*(.85+.3*R('pv'+i)),x=.35*vx+vx*u,y=-95-34*((i*5)%9)-20*R('py'+i)-190*u+520*u*u,s=(13+15*R('ps'+i))*(1+.35*u);return y>30||u>1.6?null:<g key={i} transform={`translate(${f1(x)},${f1(y)}) rotate(${f1(120*u*(i%2?1:-1)+40*i)}) scale(${(s/20).toFixed(3)})`}><path d="M-20,-4C-20,-18 -4,-20 8,-17C22,-13 22,2 16,11C8,20 -8,17 -14,12C-20,8 -20,2 -20,-4Z" fill={i%3?RED.k3:RED.hot}/><path d="M-15,-6C-13,-15 -2,-16 7,-14C2,-8 -8,-6 -15,-6Z" fill={i%3?'#7cb0ff':'#ffb45c'}/></g>})}
  </g></g>
 {/* sparks that drift out of the tenth */}{N(12).map(i=>{const u=(t*(.09+.08*R('sk'+i))+R('sf'+i))%1,x=1000-560*u*(.4+.6*R('sx'+i)),y=470-330*R('sy'+i)*u-40*S(u*6+i);return <circle key={i} cx={f1(x)} cy={f1(y)} r={f1((2+3*R('sr'+i))*S(u*Math.PI))} fill={i%3?RED.hot:RED.sun}/>})}
 {/* four more who watch, only round shadows */}<g transform={cam(.7,1000,720)}>{[[846,652,.9,0],[968,676,1,1],[1098,664,.94,2],[1218,646,1.08,3]].map(([x,y,s,i])=>{const q=2*life(t,i*3+1),d=(o:number)=><g transform={`translate(${o},${-o*.6})`}><circle cy={-34} r={36}/>{i===0?<circle cx={-6} cy={-74} r={16}/>:i===2?<><circle cx={-24} cy={-56} r={18}/><circle cx={2} cy={-66} r={20}/><circle cx={25} cy={-54} r={16}/></>:i===3?<path d="M-36,-34C-36,-82 36,-82 38,-34C40,-12 30,2 14,4H-14C-30,2 -36,-14 -36,-34Z"/>:null}<path d="M-66,200C-68,60 -62,14 -20,4H20C62,14 68,60 66,200Z"/></g>;const [hr,hd,sk,ct,cd,cl2]=[['#cc34a8','#8c2498','#f49a70','#1cb0a4','#1480a0','#84ecd0'],['#3484f0','#3054cc','#b8603c','#f4743c','#d0445c','#ffc070'],['#9048e4','#6430c0','#f08a5c','#4cc06c','#2c8c7c','#b4f08c'],['#18a8b8','#1474a8','#c87450','#e850a4','#ac34a0','#ffa0d4']][i];return <g key={i} transform={`translate(${f1(x+q)},${f1(y+10*gasp*0)}) scale(${s}) rotate(${f1(q-4*kn)})`}><g fill={mix('#ff4c74',RED.hot,cl(.3*glow+.6*op))}>{d(3.5)}</g><g fill={hr}>{d(0)}</g>
   {/* neck, ears, coat with its collar, all seen from behind */}{i<3&&<path d={capsule(-13,-14,26,26,.4)} fill={sk}/>}<path d="M-66,200C-68,60 -62,14 -20,4H20C62,14 68,60 66,200Z" fill={ct}/><path d="M-66,200C-68,60 -62,14 -20,4C-44,34 -46,90 -34,200Z" fill={cd}/><path d={tube([[-27,10,12],[0,17,15],[27,10,12]])} fill={cl2}/>
   {i===0?<><path d="M-14,-67C-44,-58 -44,-6 -10,1C-26,-14 -30,-46 -14,-67Z" fill={hd}/><path d={tube([[-8,-58,3],[-14,-36,5],[-6,-12,3]])+tube([[4,-57,3],[6,-34,5],[3,-14,3]])+tube([[13,-56,3],[24,-36,5],[14,-12,3]])} fill={hd}/><path d={tube([[-15,-61,7],[-6,-58,8],[4,-61,7]])} fill="#ffd04c"/><path d={tube([[-14,44,7],[0,48,7],[14,44,7]])} fill={cl2}/></>
   :i===1?<><path d="M-14,-67C-44,-58 -44,-6 -10,1C-26,-14 -30,-46 -14,-67Z" fill={hd}/><path d={tube([[-4,-16,2],[-6,-6,6],[-4,2,3]])+tube([[8,-18,2],[8,-7,6],[6,2,3]])+tube([[20,-20,2],[20,-10,6],[15,-1,3]])} fill={hd}/><path d={tube([[-37,-38,7],[-26,-68,8],[0,-78,8],[26,-68,8],[37,-38,7]])} fill="#ffd04c"/><path d={capsule(-47,-48,16,30)+capsule(31,-48,16,30)} fill="#7c48e8"/></>
   :i===2?<><path d="M-28,-73C-52,-66 -44,-44 -35,-38C-40,-14 -24,0 -8,1C-24,-14 -26,-34 -22,-46C-34,-52 -34,-64 -28,-73Z" fill={hd}/>{[-34,34].map(v=><circle key={v} cx={v} cy={-26} r={7.5} fill={sk}/>)}<path d={tube([[10,-78,5],[17,-68,6],[14,-58,5]])+tube([[-6,-40,5],[-1,-30,6],[-5,-20,5]])} fill={hd}/></>
   :<><path d="M-36,-34C-36,-82 36,-82 38,-34C40,0 34,26 20,30H-22C-34,26 -40,-4 -36,-34Z" fill={hr}/><path d="M-36,-34C-36,-62 -20,-70 -8,-70C-22,-44 -20,0 -14,30H-22C-34,26 -40,-4 -36,-34Z" fill={hd}/><path d={tube([[-33,-46,8],[0,-56,8],[34,-46,8]])} fill="#ffe07c"/></>}
  </g>})}</g>
 {/* three researchers; one after the other raises a hand */}{[[164,512,1.08,0],[404,534,1.0,1],[624,522,.92,2]].map(([x,y,s,i])=>{const p={who:i,up:up(i),o:gasp,t,shut:blinks(t,[1.0+.5*i,3.9+.6*i,7.9+.2*i]),nod:2*life(t,i*5)-3*kn-5*gasp+2*S(up(i)*3)},lean=1.2*life(t,i*3+2)-2.5*kn-3*gasp;return <g key={i} transform={cam(.45,300,720)}><g transform={`translate(${f1(x+12*op)},${f1(y-6*up(i)+3*life(t,i))}) rotate(${f1(lean)}) scale(${s})`}><g transform="translate(5,-3)"><Seer {...p} flat={mix('#ff4a5c','#ffb45c',cl(.2*glow+.7*op))}/></g><Seer {...p}/></g></g>})}
 {!l.bare&&t>q3-.1&&<g transform={`translate(${f1(lp(-660,36,say2))},26)`}><path d={capsule(0,0,590,56)} fill={RED.wine}/><Say x={26} y={38} s={30} a="end">over 1 in 3 AI researchers say: at least</Say></g>}
 {!l.bare&&t>ten-.1&&<g transform={`translate(44,${f1(190+34*(1-say))})`} opacity={go(t,ten-.05,.1)}><Say x={0} y={0} s={lp(116,100,say)} a="end" c={RED.sun}>1 in 10</Say></g>}
 {!l.bare&&t>ten+.5&&<g transform={`translate(384,${f1(124+34*(1-say3))})`} opacity={go(t,ten+.5,.16)}><path d={capsule(0,0,338,50)} fill={RED.red}/><Say x={20} y={34} s={26} a="end">risk of human extinction</Say></g>}</Full>};
/** behind the tenth: an empty town, round masses with bites taken out, no lit window, a low sun in a red sky; same measures as the gate (foot 0,0) */
export const Ruin=({id,t,k}:any)=>{const win=(P:number[][],c:string,w=13,h=19)=>P.map(([x,y,s=1],i)=><path key={i} d={capsule(x,y,w*s,h*s)} fill={c}/>),sky='#ff5c50',far='#d82c68',mid='#8c1c84',near='#5c1c94';return <g transform={`translate(0,${f1(14*(1-k))})`}><rect x={-240} y={-500} width={480} height={560} fill="#ff3450"/>
 <circle cx={6} cy={-246} r={190} fill={sl(id+'s')}/><circle cx={6} cy={-246} r={46} fill="#ffe4a0"/>
 <g transform={`translate(${f1(5*S(t*.5))},0)`} fill="#e4306c"><path d="M-160,-372C-160,-396 -128,-404 -112,-394C-98,-418 -58,-414 -50,-392C-28,-396 -18,-372 -36,-366H-150Z"/><path d="M40,-346C40,-364 62,-370 74,-362C86,-380 118,-376 122,-358C140,-358 146,-340 132,-336H50Z"/></g>
 {/* far: a round roof, a broken stump */}<path d="M-62,0V-128Q-62,-138 -52,-138H-46C-44,-120 -22,-120 -20,-142Q-8,-142 -8,-130V0ZM26,0V-118C26,-160 76,-160 76,-118V0Z" fill={far}/>
 {/* left: a tower with a great bite out of its head; right: one that has fallen against its neighbour */}<path d="M-172,20V-284Q-172,-298 -158,-298H-146C-150,-262 -118,-240 -96,-250C-90,-236 -80,-232 -70,-234V20Z" fill={mid}/>{win([[-138,-214],[-114,-214],[-138,-184],[-114,-184],[-92,-184],[-138,-154],[-92,-154],[-138,-124],[-114,-124],[-92,-124]],sky)}
 <path d="M104,20V-196C104,-206 112,-210 122,-206C128,-186 146,-188 152,-206H176V20Z" fill={mid}/>{win([[122,-168],[122,-138]],sky)}
 <g transform="rotate(24 40 0)"><path d="M34,10V-170C34,-180 40,-184 50,-182C52,-164 72,-162 76,-178C86,-178 90,-172 90,-164V10Z" fill="#a42484"/>{win([[46,-146],[66,-146],[46,-116],[66,-116,1],[46,-86]],sky,12,18)}</g>
 {/* the empty street runs out to us */}<path d="M-240,40V-16C-120,-30 120,-30 240,-16V40Z" fill="#b82478"/><path d="M-12,-26C-22,-10 -56,8 -96,40H84C52,8 24,-10 16,-26Z" fill="#ff7a4a"/>
 {/* near: a burst dome, round heaps */}<path d="M-170,20V-58C-170,-102 -140,-116 -122,-114C-122,-92 -100,-86 -88,-98C-72,-90 -64,-74 -64,-54V20Z" fill={near}/>{win([[-142,-62],[-112,-62]],far,17,28)}
 <path d="M-120,16C-120,-10 -98,-20 -84,-10C-74,-26 -48,-20 -46,-2C-34,-4 -28,12 -36,16Z" fill={near}/><path d="M66,18C62,-4 80,-14 92,-6C98,-34 128,-38 138,-18C158,-24 176,-8 172,18Z" fill={near}/>
 {/* a street lamp that hangs its head, dead */}<path d={tube([[58,6,12],[57,-60,10],[55,-104,10],[38,-122,10],[20,-106,10]])} fill={near}/><path d="M4,-92C4,-114 36,-114 36,-92Z" fill={near}/></g>};

export const rich7:any={r_doors:({l,t,id}:any)=>doors({l,t,id})};
export const rich7Colors:any={r_doors:'#ff2444'};
