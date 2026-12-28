/* GAIT, layer one of animals: real footfalls, joints and proportions (library/gaits.json: sources, licences, what is measured and what is read by eye). A drawing lies on top of these joints.
 *
 *   const g=gaitAt('horse','walk',t,{k:2.4});            everything in pixels round the animal: x=0 middle of the trunk, y=0 ground, up is minus, facing right
 *   <g transform={`translate(${x0+g.travel},${ground})`}> body: g.body.map(..) legs: g.legs[i].p = [root, knee/elbow, hock/wrist, fetlock, toe] </g>
 *   Put the animal at x0+g.travel and the feet stand still on the ground. Animal stays in the middle of the picture: move the ground by -g.travel.
 *
 * opt   speed (1 = true pace; stride stays, cycle gets shorter), phase 0-1, k = pixels per unit (trunk = 100 units), start = second at which it begins, toon 0-1 = bigger head by the measure in the data
 * g     legs (order for drawing: far ones first; {n:'hind'|'fore'|.., far, down, p}) | at(p) = a body point [x,y] in units carried by rise and pitch | headAt(p) = the same, with the nod of the neck (weight grows along the neck)
 *       body, tail = moved outlines | travel, stride | u = place in the cycle | rise, pitch, nod | bird: wings [{far,p:[root,wrist,tip],shape}] | ant: legs with 3 points | snake: line [[x,y,half width]..] | fish: body, fins
 * <GaitSticks/> bones over a faint body, for checking; <GaitShape/> the plain black shape (is it still this animal? then draw on) */
import React from 'react';
import {Full} from './kit';
import {GroundSlab} from './works';
import D from './gaits.json';
type V=number[];type Leg={n:string,far:boolean,down:boolean,p:V[]};
export type GaitOpt={speed?:number,phase?:number,k?:number,start?:number,toon?:number};
const A:any=D,Q=Math.PI/180,T=Math.PI*2,cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),ss=(v:number)=>{v=cl(v);return v*v*(3-2*v)},lp=(a:number,b:number,k:number)=>a+(b-a)*k,md=(v:number,n=1)=>((v%n)+n)%n;
export const gaitAnimals=():string[]=>Object.keys(A);
export const gaitsOf=(a:string):string[]=>Object.keys(A[a].gaits);
export const bodyOf=(a:string)=>A[a].body;
const cub=(a:number,b:number,c:number,d:number,f:number)=>.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f*f*f);
/** value of a table that goes round */
const tab=(a:V,q:number)=>{const n=a.length,i=Math.floor(q),f=q-i;return cub(a[md(i-1,n)],a[md(i,n)],a[md(i+1,n)],a[md(i+2,n)],f)};
const ray=(d:number):V=>[Math.cos(d*Q),Math.sin(d*Q)],turn=(p:V,o:V,d:number):V=>{const c=Math.cos(d*Q),s=Math.sin(d*Q),x=p[0]-o[0],y=p[1]-o[1];return [o[0]+x*c-y*s,o[1]+x*s+y*c]};
/** joint between a and b; s=1 knee forward, -1 elbow back */
export const joint=(a:V,b:V,l1:number,l2:number,s:number):V=>{const x=b[0]-a[0],y=b[1]-a[1],r=cl(Math.hypot(x,y),Math.abs(l1-l2)+.01,l1+l2-.01),t=Math.atan2(y,x)-s*Math.acos(cl((l1*l1+r*r-l2*l2)/(2*l1*r),-1,1));return [a[0]+l1*Math.cos(t),a[1]+l1*Math.sin(t)]};
const wave=(w:V,u:number)=>w[0]*Math.cos(T*w[1]*(u-w[2]));
const legAt=(l:any,S:number,p:number,root:V)=>{p=md(p);const M=12,d=l.duty,down=p<d,q=down?M*p/d:M+M*(p-d)/(1-d);let toe:V;
 if(down)toe=[l.x0-S*p,0];else{const w=q-M,i=Math.min(M-1,Math.floor(w)),f=w-i,X=[...l.swing[0],l.x0],Y=[...l.swing[1],0],g=(a:V,j:number)=>a[cl(j,0,M)];toe=[cub(g(X,i-1),X[i],X[i+1],g(X,i+2),f),Math.min(0,cub(g(Y,i-1),Y[i],Y[i+1],g(Y,i+2),f))]}
 const a=ray(tab(l.pastern,q)),b=ray(tab(l.cannon,q)),fet=[toe[0]-l.len[3]*a[0],Math.min(-1,toe[1]-l.len[3]*a[1])],h=[fet[0]-l.len[2]*b[0],fet[1]-l.len[2]*b[1]];
 return {down,p:[root,joint(root,h,l.len[0],l.len[1],l.bend),h,fet,toe]}};
export const gaitAt=(animal:string,gait:string,t:number,o:GaitOpt={}):any=>{
 const an=A[animal];if(!an)throw new Error(`gait: no animal "${animal}". There are: ${gaitAnimals().join(' ')}`);const g=an.gaits[gait];if(!g)throw new Error(`gait: "${animal}" has no "${gait}". There are: ${gaitsOf(animal).join(' ')}`);
 const B=an.body,k=o.k??1,c0=Math.max(0,t-(o.start||0))*(o.speed??1)/g.cycle,u0=c0+(o.phase||0),u=md(u0),px=(p:V):V=>[p[0]*k,p[1]*k,...p.slice(2)],P=(a:V[])=>a.map(px),out=(r:any)=>({animal,gait,k,u,stride:g.travel*k,cycle:g.cycle/(o.speed??1),...r});
 if(animal==='snake'){ // the curve lies still, the snake slides along it
  const N=60,L=B.length,ph=(q:number)=>g.bend*Math.sin(T*q/g.wave);let mc=0;for(let i=0;i<48;i++)mc+=Math.cos(g.bend*Q*Math.sin(T*i/48))/48;
  const adv=u0*g.wave,line:V[]=[];let x=0,y=0;const d=L/N;{const m=24,r=md(adv,g.wave)/m;for(let i=0;i<m;i++)y+=r*Math.sin(ph((i+.5)*r)*Q)}
  for(let i=0;i<=N;i++){const s=i/N,h=B.half;let j=0;while(j<h.length-2&&s>h[j+1][0])j++;line.push([x+L*mc/2,y,lp(h[j][1],h[j+1][1],cl((s-h[j][0])/(h[j+1][0]-h[j][0])))]);x-=d*Math.cos(ph(adv-(i+.5)*d)*Q);y-=d*Math.sin(ph(adv-(i+.5)*d)*Q)}
  return out({line:line.map(p=>[p[0]*k,p[1]*k*.45-8*k,p[2]*k]),travel:(adv-(o.phase||0)*g.wave)*mc*k,stride:g.wave*mc*k,legs:[],head:ph(adv)*.6})}
 const travel=c0*g.travel*k;
 if(animal==='fish'){const nose=50,[a,b,c]=g.a,at=(p:V):V=>{const s=(nose-p[0])/100,z=100*(a+b*s+c*s*s)*Math.sin(T*(u-s/g.wave));return px([p[0]+z*g.yaw,p[1]+z*.12])};
  return out({body:B.outline.map(at),fins:B.fins.map((f:V[])=>f.map(at)),pectoral:B.pectoral.map(at),eye:at(B.eye),at,travel,legs:[]})}
 if(animal==='ant'){const legs:Leg[]=[];for(const far of[true,false])[2,1,0].forEach(i=>{const d=g.duty[i],p=md(u-g.phase[far?'far':'near'][i]),S=g.travel,m=B.foot[i],w=(p-d)/(1-d),down=p<d,c=B.coxa[i],f:V=[(down?m+S*d/2-S*p:m-S*d/2+S*d*ss(w))+(far?3:0),(down?0:-g.lift*Math.sin(Math.PI*w))-(far?5:0)],kn:V=[lp(c[0],f[0],.5),c[1]+B.knee[i]-(far?3:0)];legs.push({n:['fore','middle','hind'][i],far,down,p:P([c,kn,f])})});
  return out({legs,travel,thorax:P(B.thorax),jaw:P(B.jaw),antenna:B.antenna.map((a:V[],j:number)=>P(a.map((p,i)=>turn(p,a[0],i*2.5*Math.sin(T*(u*.5+j*.3)))))),gaster:B.gaster,petiole:B.petiole,head:B.head})}
 const rise=wave(g.rise,u),pitch=wave(g.pitch,u);
 if(animal==='bird'){const n=g.arm.length,q=u*n,arm=tab(g.arm,q),hand=tab(g.hand,q),op=tab(g.open,q),sw=tab(g.sweep,q),mm=B.wingHalf??150,la=mm*.42,lh=mm*.58*op,at=(p:V):V=>px(turn([p[0],p[1]-rise],[0,0],-pitch));
  const wings=[true,false].map(far=>{const v=far?-.3:.34,r:V=[B.wingRoot[0],B.wingRoot[1]-(far?5:0)],up=(d:number,L:number)=>-Math.sin(d*Q)*L+Math.cos(d*Q)*L*v,w:V=[r[0]+8+sw*.35,r[1]+up(arm,la)],tp:V=[w[0]+sw*.8-lh*.18*Math.abs(Math.cos(hand*Q))-8,w[1]+up(hand,lh)],[c1,c2,c3]=B.wingChord,m:V=[lp(w[0],tp[0],.55),lp(w[1],tp[1],.55)];
   const sh:V[]=[[r[0]+12,r[1]+2],[lp(r[0],w[0],.6)+11,lp(r[1],w[1],.6)],[w[0]+5,w[1]],[m[0]+4,m[1]],[tp[0]+1,tp[1]],[m[0]-c3,lp(m[1],tp[1],.12)],[w[0]-c2,lp(w[1],r[1],.08)],[lp(r[0],w[0],.45)-c1+4,lp(r[1],w[1],.4)],[r[0]-c1,r[1]+4]];return {far,p:[r,w,tp].map(at),shape:sh.map(at)}});
  return out({body:B.outline.map(at),wings,eye:at(B.eye),at,travel,rise:rise*k,pitch,legs:[]})}
 // walkers with trunk, neck and jointed legs
 const c:V=[0,-(B.neck[1]*-.75)],N=B.neck as V,far=B.outline.reduce((b:V,p:V)=>p[0]>=N[0]-2&&Math.hypot(p[0]-N[0],p[1]-N[1])>Math.hypot(b[0]-N[0],b[1]-N[1])?p:b,N),fl=Math.hypot(far[0]-N[0],far[1]-N[1])||1,dir=[(far[0]-N[0])/fl,(far[1]-N[1])/fl],nod=wave(g.neck,u)+(B.lift||0);
 let dx=0;if(g.hold){const h=g.hold,p=md(u*2)/1,R=g.travel/2*h;dx=p<h?R*(.5-p/h):R*(-.5+ss((p-h)/(1-h)))}
 const w=(p:V)=>ss(((p[0]-N[0])*dir[0]+(p[1]-N[1])*dir[1])/N[2]),raw=(p:V):V=>{const q=turn(p,c,-pitch);return [q[0],q[1]-rise]},at=(p:V):V=>px(raw(p));
 const headAt=(p:V):V=>{const m=w(p);const z=1+(o.toon||0)*((B.headUp||1)-1)*m;let q=turn([N[0]+(p[0]-N[0])*z,N[1]+(p[1]-N[1])*z],N,-nod*m);if(B.trunk&&p[0]>56&&p[1]>B.trunk[1]){const h=cl((p[1]-B.trunk[1])/52);q=turn(q,B.trunk,-9*h*Math.cos(T*(u-.1-h*.12)))}return px(raw([q[0]+dx*m,q[1]]))};
 const legs:Leg[]=[];const add=(n:'hind'|'fore',isFar:boolean)=>{const l=g.legs[n];if(!l)return;const f=isFar?(n==='fore'&&g.foreFar!==undefined?g.foreFar:g.far):0,r=legAt(l,g.travel,u-f-(n==='fore'?g.lag||0:0),raw(l.root));legs.push({n,far:isFar,down:r.down,p:P(r.p)})};
 add('hind',true);add('fore',true);add('hind',false);add('fore',false);
 const m=B.tail.length,tail=B.tail.map((p:V,i:number)=>at(turn(p,B.tail[0],i/(m-1||1)*g.tail[0]*Math.sin(T*(g.tail[1]*(u-g.tail[2])-i*.1)))));
 return out({body:B.outline.map(headAt),extra:B.extra.map((e:any)=>({...e,poly:e.poly&&e.poly.map(e.at==='head'?headAt:at),line:e.line&&e.line.map(headAt),blob:e.blob&&[...headAt(e.blob),e.blob[2]*k]})),tail,legs,at,headAt,travel,rise:rise*k,pitch,nod,hold:dx*k,flap:animal==='penguin'?6*Math.sin(T*u):0,roll:g.roll?wave(g.roll,u):0})};
/** smooth closed line through points */
export const through=(p:V[],shut=true)=>{const n=p.length,g=(i:number)=>shut?p[md(i,n)]:p[cl(i,0,n-1)];let d=`M${p[0][0].toFixed(2)} ${p[0][1].toFixed(2)}`;for(let i=0;i<(shut?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),e=g(i+2);d+=`C${[b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(e[0]-b[0])/6,c[1]-(e[1]-b[1])/6,c[0],c[1]].map(v=>v.toFixed(2)).join(' ')}`}return d+(shut?'Z':'')};
/** limb of growing and shrinking width: p points, h half widths */
export const tube=(p:V[],h:V)=>{let d='';p.forEach(([x,y],i)=>{const r=Math.max(.3,h[Math.min(i,h.length-1)]);d+=`M${x-r} ${y}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0Z`;if(i){const [a,b]=p[i-1],q=Math.max(.3,h[Math.min(i-1,h.length-1)]),l=Math.hypot(x-a,y-b)||1,nx=-(y-b)/l,ny=(x-a)/l;d+=`M${a+nx*q} ${b+ny*q}L${x+nx*r} ${y+ny*r}L${x-nx*r} ${y-ny*r}L${a-nx*q} ${b-ny*q}Z`}});return d};
const Foot=({kind,p,k}:any)=>{const f=p[3],t=p[4],a0=Math.atan2(t[1]-f[1],t[0]-f[0])/Q,a=a0<-60?a0+360:a0,s=(x:number,y:number)=>`translate(${t[0]},${t[1]}) rotate(${x}) scale(${k})`,flat=cl(t[1]/k/-10);
 if(kind==='hoof')return <path transform={s((a-55)*.8*flat,0)} d="M-6.5 -7L1.5 -7.5L4.6 -.6Q4.6 0 3.6 0L-6 0Q-7.6 0 -7.2 -1.4Z"/>;
 if(kind==='paw')return <path transform={s((a-20)*.7*flat,0)} d="M-11 -4Q-10 -8 -3 -7.5Q5 -7 5 -2.4Q5 0 2 0L-9 0Q-11.5 0 -11 -4Z"/>;
 if(kind==='pad')return <path transform={s((a-45)*.8*flat,0)} d="M-15 -9L0 -10Q4 -4 3.5 -1.5Q3.5 0 1 0L-14 0Q-17 0 -16 -4Z"/>;
 const g=`translate(${f[0]},${f[1]}) rotate(${a}) scale(${k})`;
 if(kind==='toes2')return <g transform={g}><path d="M-3 -3.2Q8 -4 15 -1Q17 .6 15 2.2Q5 3 -3 3Z"/></g>;
 if(kind==='toes3')return <g transform={`translate(${t[0]},${t[1]}) rotate(${(a-32)*flat*1.1}) scale(${k})`} fill="none" stroke="currentColor" strokeWidth={3} strokeLinecap="round"><path d="M-5 -3L10 -1M-5 -3L6 -5M-5 -3L-13 -1"/></g>;
 return <g transform={g}><path d="M-3 -4Q12 -5 24 -1.5Q27 1 24 2.5L0 3Q-5 2 -3 -4Z"/></g>};
/** leg points for drawing flesh: the root goes down the thigh or arm until the round top stays inside the back */
export const fleshOf=(animal:string,q:Leg):V[]=>{const f=bodyOf(animal).from?.[q.n==='fore'?1:0]??0,[a,b]=q.p;return [[lp(a[0],b[0],f),lp(a[1],b[1],f)],...q.p.slice(1)]};
/** the plain shape in one colour: far = colour of the legs and wing on the other side */
export const GaitShape=({animal,gait,t,c='#111',far,...o}:any)=>{const g=gaitAt(animal,gait,t,o),B=bodyOf(animal),k=g.k,F=far||c,H=(a:V)=>a.map(v=>v*k),L=(q:Leg,i:number)=>{const h=H(q.n==='fore'?B.foreHalf:B.hindHalf),W=fleshOf(animal,q).map((p:V,j:number)=>j>2?[p[0],Math.min(p[1],j===4?p[1]-h[4]:-h[j])]:p);return <g key={i} fill={q.far?F:c} color={q.far?F:c}><path d={tube(W,h)}/><Foot kind={B.foot} p={q.p} k={k*(B.footSize||1)}/></g>};
 if(g.line){const l=g.line as V[],h=l[0],b=l[2],a=Math.atan2(h[1]-b[1],h[0]-b[0])/Q;return <g fill={c}><path d={tube(l,l.map(p=>p[2]))}/><g transform={`translate(${h[0]},${h[1]}) rotate(${a}) scale(${k})`}><path d="M-10 -5Q-2 -10 6 -7Q15 -4 16 0Q15 4 6 7Q-2 10 -10 5Z"/><path d="M15 0L23 -1L27 -4M23 -1L27.5 2" stroke={c} strokeWidth={1.2} fill="none"/></g></g>}
 if(animal==='fish')return <g fill={c}>{g.fins.map((f:V[],i:number)=><path key={i} d={through(f)}/>)}<path d={through(g.body)}/><circle cx={g.eye[0]} cy={g.eye[1]} r={2.2*k} fill="#fff" opacity={.9}/></g>;
 if(animal==='bird')return <g>{g.wings.map((w:any,i:number)=><g key={i} fill={w.far?F:c}>{i===1&&<path d={through(g.body)} fill={c}/>}<path d={through(w.shape)}/></g>)}</g>;
 if(animal==='ant'){const E=(e:V,i:number)=><ellipse key={i} cx={e[0]*k} cy={e[1]*k} rx={e[2]*k} ry={e[3]*k} transform={`rotate(${e[4]},${e[0]*k},${e[1]*k})`}/>;return <g fill={c}>{g.legs.map((q:Leg,i:number)=><path key={i} fill={q.far?F:c} d={tube([q.p[0],q.p[1],[lp(q.p[1][0],q.p[2][0],.62),lp(q.p[1][1],q.p[2][1],.66)],q.p[2]],H([2.2,1.7,1,.7]))}/>)}{[g.gaster,g.petiole,g.head].map(E)}<path d={through(g.thorax)}/><path d={through(g.jaw)}/>{g.antenna.map((a:V[],i:number)=><path key={i} d={tube(a,H([1.1,1,1.1,1.2]))}/>)}</g>}
 const X=g.extra.map((e:any,i:number)=>e.blob?<circle key={i} cx={e.blob[0]} cy={e.blob[1]} r={e.blob[2]}/>:e.line?<path key={i} d={through(e.line,false)} fill="none" stroke={c} strokeWidth={e.w*2*k} strokeLinecap="round" strokeLinejoin="round"/>:e.tone&&!far?null:<path key={i} d={through(e.poly)} fill={e.tone?F:c} transform={e.at==='flipper'?`rotate(${14+g.flap*2},${e.poly[0][0]},${e.poly[0][1]})`:undefined}/>);
 return <g fill={c}>{g.legs.filter((q:Leg)=>q.far).map(L)}{g.tail.length>1&&<path d={tube(g.tail,H(B.tailHalf))}/>}{B.tuft>0&&<ellipse cx={g.tail[g.tail.length-1][0]} cy={g.tail[g.tail.length-1][1]} rx={B.tuft*k*1.5} ry={B.tuft*k} transform={`rotate(${Math.atan2(g.tail[g.tail.length-1][1]-g.tail[g.tail.length-2][1],g.tail[g.tail.length-1][0]-g.tail[g.tail.length-2][0])/Q},${g.tail[g.tail.length-1]})`}/>}<path d={through(g.body)}/>{X}{g.legs.filter((q:Leg)=>!q.far).map(L)}</g>};
/** bones for checking: near red (hind) and orange (fore), far blue and green; a ring on every planted foot */
export const GaitSticks=({animal,gait,t,body=true,...o}:any)=>{const g=gaitAt(animal,gait,t,o),k=g.k,C=(q:Leg)=>q.far?(q.n==='fore'?'#12a150':'#1f6fff'):q.n==='fore'?'#ff8a00':'#e3172a',W=1.6*k,ln=(p:V[],c:string,i:any)=><g key={i} stroke={c} fill={c} strokeWidth={W}><path d={'M'+p.map(q=>q.slice(0,2).join(' ')).join('L')} fill="none" strokeLinejoin="round"/>{p.map((q,j)=><circle key={j} cx={q[0]} cy={q[1]} r={1.7*k} stroke="none"/>)}</g>;
 return <g>{body&&g.body&&<path d={through(g.body)} fill="#0002" stroke="#0007" strokeWidth={.6*k}/>}{g.line&&ln(g.line.filter((_:V,i:number)=>i%3===0),'#e3172a','l')}{g.thorax&&<path d={through(g.thorax)} fill="#0003"/>}{g.tail?.length>1&&ln(g.tail,'#7a4bd0','t')}{g.legs.map((q:Leg,i:number)=>ln(q.p,C(q),i))}{g.wings?.map((w:any,i:number)=>ln(w.p,w.far?'#1f6fff':'#e3172a','w'+i))}{g.legs.filter((q:Leg)=>q.down).map((q:Leg,i:number)=>{const f=q.p[q.p.length-1];return <circle key={'d'+i} cx={f[0]} cy={f[1]} r={4*k} fill="none" stroke={C(q)} strokeWidth={.8*k}/>})}</g>};
/** test sheet: items [[animal,gait,x,ground,k,speed,phase]], mode shape | sticks | both, move = the animals really travel */
export const gait:any={
 gaits:({l,t}:any)=><Full><rect x={-10} y={-10} width={1300} height={740} fill={l.bg||'#ffd21f'}/>{[...new Set((l.items||[]).filter((a:any[])=>!['bird','fish'].includes(a[0])).map((a:any[])=>a[3]))].map((y:any)=><g key={'s'+y} transform={`translate(640,${y+14}) scale(1,.22)`}><GroundSlab x={0} y={0} w={1250} h={60} c={['#f3bf12','#fbe27a','#e0a800','#c88f00']}/></g>)}{(l.items||[]).map((a:any[],i:number)=>{const o={animal:a[0],gait:a[1],t,k:a[4],speed:(a[5]??1)*(l.pace??1),toon:l.toon,phase:a[6]||0},g=gaitAt(a[0],a[1],t,o),mv=l.move?g.travel:0,step=40*a[4],off=l.move?0:-md(g.travel,step),ground=!['bird','fish'].includes(a[0]);return <g key={i} transform={`translate(${a[2]},${a[3]})`}>{ground&&<g stroke="#0006" strokeWidth={2}><path d={`M${-95*a[4]} 1H${95*a[4]}`}/>{[-2,-1,0,1,2].map(j=><path key={j} d={`M${off+j*step} 1v7`}/>)}</g>}<g transform={`translate(${mv},0)`}>{l.mode!=='sticks'&&<GaitShape {...o} far={l.far}/>}{(l.mode==='sticks'||l.mode==='both')&&<GaitSticks {...o} body={l.mode==='sticks'}/>}</g>{l.names&&<text y={26} fontSize={17} textAnchor="middle" fill="#0009">{a[0]} {a[1]}</text>}</g>})}</Full>,
};
export const gaitColors:Record<string,string>={gaits:'#ffd21f'};
