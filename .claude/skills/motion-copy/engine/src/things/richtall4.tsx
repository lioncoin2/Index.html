/** Phone picture of the film "100 years" (720 x 1280, `<Tall>`), in the look `rich`: drawing and colours of the wide picture r_lock (`rich4.tsx`), arrangement of the first tall film: same pieces, colours, people and words, composed tall. `cues` = protein, shape, drugs, months, AI, million.
 * rt_lock: the girl stands large, a lens grows out of her chest, we go in > the heap of round balls, "?" and PROTEIN > the capsule and its small sad pal come from the right, two knocks in vain > the man with the torch below left: three jumps of time, each one a page that sweeps over him, his beard has grown behind it and the page lies on the ground > the lamp comes straight from above, its light goes down through the heap, the slot opens, the capsule slips in > we go back: solved shapes to every edge, 200,000,000.
 * Movement: everything that idles runs on `beat`, so the picture rests between the events; in the rest before "AI" only the snail lives. Pieces to use again: Bit (single things taken out of a finished wide room by their number and set up anew), ScanCone (light that comes down with a bright front), Balloons (shapes that come in from the edges when the camera goes back). */
import React from 'react';
import {Tall,R,go,mix,Say,beat} from './kit';
import {step,life,shake} from './act';
import {soft} from './parts';
import {INK,Soft,Shine,Ground} from './bright';
import {HERO,SLOT,PINK,DARK,GlossBalls,ToyPill,Slot,Vein,Cell,Cells,Tissue,Fingers,Nerve,NearVessel,Field,CellPal,Mist,FOG,Plate,Leaf,ScanLamp,ToyGirl,Nook,SeekerMan,Snail,Other,Tiny,OTHER} from './rich4';
type V=number[];
const S=Math.sin,C=Math.cos,PI=Math.PI,N=(n:number)=>Array.from({length:Math.max(0,n)},(_,i)=>i),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,f1=(v:number)=>v.toFixed(1),sl=(i:string)=>`url(#${i})`;
const RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const},ell=(x:number,y:number,a:number,b=a)=>`M${f1(x-a)},${f1(y)}a${f1(a)},${f1(b)} 0 1 0 ${f1(2*a)},0a${f1(a)},${f1(b)} 0 1 0 ${f1(-2*a)},0Z`;
const mix3=(a:string[],b:string[],k:number)=>a.map((c,i)=>mix(c,b[i],k));

/** `Ground` for a tall stage: the light is a tall oval */
const TGround=({x=360,y=520,r=820,...q}:any)=><g transform="scale(.72,1.7)"><Ground x={x/.72} y={y/1.7} r={r} {...q}/></g>;
/** parts of a finished wide room: K = the children of its picture, ix = their numbers; the point `from` of the wide room comes to `to`, k = size (or [across, down]) */
const span=(a:number,b:number)=>N(b-a+1).map(i=>a+i);
export const Bit=({K,ix,from=[0,0],to=[0,0],k=1}:any)=><g transform={`translate(${to[0]},${to[1]}) scale(${k}) translate(${-from[0]},${-from[1]})`}>{ix.map((i:number)=><React.Fragment key={i}>{K[i]}</React.Fragment>)}</g>;
/** the child's room, stood up for a tall picture: the same wall, floor and things as in the wide one, the line where the wall meets the floor lies at 948 */
const TNook=({id,t}:any)=>{const K=(Nook as any)({id,t}).props.children;return <g>
 <Bit K={K} ix={span(0,6)} from={[640,616]} to={[360,948]} k={1.54}/><Bit K={K} ix={[7,8]} from={[640,616]} to={[360,948]} k="1.54,2.4"/>
 <Bit K={K} ix={[15,16]} from={[268,0]} to={[116,12]} k=".7,1.1"/>
 <Bit K={K} ix={[55]} from={[1010,0]} to={[566,-4]} k={1.1}/><Bit K={K} ix={span(43,54)} from={[754,44]} to={[556,178]} k={1.14}/>
 <Bit K={K} ix={[41]} from={[582,143]} to={[272,200]} k={1.15}/><Bit K={K} ix={span(33,40)} from={[237,616]} to={[97,948]} k={1.42}/>
 <Bit K={K} ix={span(62,69)} from={[1082,322]} to={[562,608]} k={.92}/><Bit K={K} ix={span(70,77)} from={[1180,404]} to={[624,694]} k={1.02}/><Bit K={K} ix={[42]} from={[582,256]} to={[484,690]} k={1.08}/>
 <Bit K={K} ix={span(78,81)} from={[634,650]} to={[418,958]} k={.98}/><Bit K={K} ix={[86]} from={[1100,672]} to={[582,964]} k={.87}/>
 <Bit K={K} ix={span(9,13)} from={[420,690]} to={[330,1140]} k="1.32,2"/><path d="M196,1000C300,980 420,984 480,1004C420,1022 270,1024 186,1016Z" fill="#2c1ca8" opacity={.55}/>
 <Bit K={K} ix={span(82,85)} from={[840,702]} to={[352,1150]} k={1.36}/><Bit K={K} ix={[87]} from={[24,716]} to={[58,1262]} k={1.4}/><g transform="translate(720,0) scale(-1,1)"><Bit K={K} ix={span(78,81)} from={[634,650]} to={[96,1300]} k={1.75}/></g></g>};

/* ---------- inside of the body, tall: the pieces of the wide one (BodyDeep) in the same layers, for a tall stage ---------- */
/** `Fingers` without what lies beside the tall stage */
const TFingers=(p:any)=>{const [a,foot,rows]=(Fingers as any)(p).props.children,cut=(L:any[],w:number)=>L.slice(Math.floor(150/w),Math.ceil(950/w));return <g>{cut(a,p.w)}{foot}{rows.map((r:any,i:number)=><g key={i}>{cut(r.props.children,p.w*.62)}</g>)}</g>};
/** wide layer laid on its side: across becomes down, the light stays at the upper left */
const Lay=({children}:any)=><g transform="matrix(0,1,1,0,0,0)">{children}</g>;
const WEAR=[['#ff9ca4','#f04c78','#b0248c'],['#f4e4ff','#c8a0f8','#8c50e0'],['#ffe89c','#f8b848','#d85c78'],['#a0f4dc','#30bcb4','#1c74bc'],['#9cc8ff','#4c84f8','#3440d0'],['#a4ecff','#5478f0','#6c84fc'],['#ffd48c','#f88c54','#c8408c'],['#ffb8e4','#dc54c8','#8424c0']];
const NEAR:V[][]=[[[-60,196,44],[110,232,34],[300,196,40],[470,250,28],[610,226,38],[790,290,46]],[[800,470,46],[706,560,34],[676,690,27],[712,830,34],[690,960,27],[760,1080,44]],[[-70,470,46],[10,560,34],[44,690,27],[8,820,36],[30,930,27],[-60,1040,48]]],
 FAR:[V[],string[]][]=[[[[-60,690,17],[180,790,12],[400,740,18],[580,830,12],[790,770,17]],['#7c20c0','#c83cd0']],[[[150,-40,16],[216,90,12],[130,330,17],[190,520,12],[140,860,18],[230,1180,14]],['#4428cc','#6470f8']],[[[560,-40,17],[530,120,12],[600,360,17],[560,640,12],[610,980,18]],['#8c24b8','#e44cb4']],[[[-60,110,9],[150,60,7],[360,96,8],[560,50,6],[780,120,8]],['#b0309c','#f8648c']],[[[-60,872,9],[160,840,7],[360,868,9],[560,806,7],[790,860,9]],['#2c50cc','#40a0f0']]],
 /** larger cells that keep their place in the gaps [x, y, size, kind] */
 POST:V[]=[[72,338,.95,1],[664,340,.84,3],[92,96,.66,0],[654,142,.8,7],[66,616,.8,4],[300,838,.66,0],[438,800,.56,5],[232,806,.5,2],[690,800,.6,7],[676,470,.5,6],[36,770,.6,3],[250,56,.46,2],[446,52,.5,6]];
/** even hill of tissue behind the ledge: the quiet ground of the spoken words */
const Hill=({id}:any)=>{const top=(x:number)=>896+10*S(x*.009+1.2);return <Soft id={id} d={soft([[-90,900],...N(8).map(i=>[-20+i*110,top(-20+i*110)]),[830,900],[830,1160],[-90,1160]],true)} c={['#a43cd8','#7028c4','#4c1cb0']} l={[.1,-1]} g={9}>{N(26).map(i=>{const x=-10+i*29,y=top(x)+18+3*S(i*2);return <g key={i}><ellipse cx={f1(x)} cy={f1(y)} rx={11} ry={7} fill="#b44cdc"/><ellipse cx={f1(x+2)} cy={f1(y+1)} rx={4.5} ry={3} fill="#6424bc"/></g>})}</Soft>};
const Folds=({id,t}:any)=>{const T=(Tissue as any)({id:id+'tw',t}).props.children.filter((_:any,i:number)=>i%18>0&&i%18<12);return <g><Lay>{T}</Lay>
 <TFingers id={id+'v1'} t={t} y={8} h={96} w={84} c={['#c040d8','#9c2ccc','#6c1cb8']} core="#f060a8" f={-1}/>
 <TFingers id={id+'v2'} t={t+3} y={880} h={118} w={92} c={['#d850d0','#a834d0','#7424c4']} core="#ff8c9c"/>
 {FAR.map(([P,c],i)=><Vein key={i} P={P} t={t} s={i+4} v={.03} n={20} m={5} ring={2} c={c} b={i%2?['#a4b0ff','#5450e0']:['#ff8c9c','#c0307c']}/>)}
 <Lay><Cells id="cl" t={t} n={34} far={.42}/></Lay>
 {POST.map(([x,y,s,m],i)=><g key={i} transform={`translate(${f1(x+6*S(t*.7+i*2))},${f1(y+8*S(t*.9+i))}) rotate(${f1((m===4?-24:i*50)+9*S(t*.6+i))}) scale(${s})`}><g transform="translate(9,11)" opacity={.4}><ellipse rx={40} ry={34} fill="#4414a8"/></g><Cell m={m} c={WEAR[m].map(c=>mix(c,'#8424cc',.1))} t={t} s={i}/></g>)}
 {NEAR.map((P,i)=><Vein key={i} P={P} t={t} s={i} c={i===1?['#2c28bc','#3478f0']:undefined} b={i===1?['#b09cff','#5c40d8']:undefined}/>)}
 <Hill id={id+'hi'}/><TFingers id={id+'v3'} t={t+1} y={1112} h={86} w={66} c={['#44b4f4','#2c78e8','#2c40cc']} core="#7ce8e0"/></g>};
/** the ledge in front, over the whole width: shelf for the man, then it runs down; layers of cells, feelers, pebbles as in the wide `Ledge` */
const TLedge=({id,t,c}:any)=>{const e=(k:number)=>mix(c[1],c[2],k),top=(x:number)=>x<160?984:x<290?lp(984,1040,((x-160)/130)**1.4):x<400?lp(1040,1074,(x-290)/110):1074-8*S((x-400)/320*PI);return <g>
 {N(13).map(i=>{const x=[14,38,206,262,322,362,410,452,496,548,600,648,694][i],y=top(x)+4,h=13+15*R('lf'+i),q=3*S(t*1.8+i),c0=['#3cc8c0','#ff7ca4','#ffb454'][i%3];return <g key={i}><path d={`M${x},${f1(y+6)}Q${f1(x+q*.3)},${f1(y-h*.5)} ${f1(x+q)},${f1(y-h)}`} {...RD} stroke={mix(c0,c[1],.55)} strokeWidth={5}/><path d={i%2?`M${f1(x+q-7)},${f1(y-h-7)}L${f1(x+q)},${f1(y-h)}L${f1(x+q+7)},${f1(y-h-7)}`:`M${f1(x+q)},${f1(y-h)}h.1`} {...RD} stroke={mix(c0,c[1],.22)} strokeWidth={i%2?5:12}/></g>})}
 <Soft id={id} d={soft([[-90,980],[40,984],[150,984],[232,1000],[288,1040],[400,1074],[560,1064],[820,1090],[820,1420],[-90,1420]],true)} c={c} l={[.3,-1]} g={14}>
  <path d="M-90,1100Q120,1066 300,1118T560,1140T820,1150V1420H-90Z" fill={e(.2)}/><path d="M-90,1190Q90,1160 280,1200T560,1226T820,1220V1420H-90Z" fill={e(.45)}/>
  {N(28).map(i=>{const x=-6+i*27+5*S(i*3),y=top(x)+30+(i%2)*5;return <g key={i}><ellipse cx={f1(x)} cy={f1(y)} rx={12} ry={8} fill={mix(c[0],c[1],.35)}/><ellipse cx={f1(x+2)} cy={f1(y+1)} rx={5} ry={3.4} fill={e(.6)}/></g>})}
  {N(19).map(i=>{const x=8+i*40,y=1098+34*go(x,120,300)+12*S(i*1.3)+(x>430?18:0);return <g key={i}><circle cx={x} cy={f1(y)} r={8+4*R('lp'+i)} fill={mix(['#ff7ca4','#8c6cfc','#3cb8d0'][i%3],c[1],.5)}/><circle cx={x-2} cy={f1(y-2)} r={3.4} fill={mix(c[0],'#ffffff',.25)} opacity={.7}/></g>})}
  {N(15).map(i=>{const x=-4+i*52,y=1206+14*S(i*.8)+(i%2)*46;return <g key={i}><ellipse cx={x} cy={f1(y)} rx={20} ry={12} fill={e(.3)}/><ellipse cx={x+3} cy={f1(y+2)} rx={8} ry={5} fill={e(.85)}/></g>})}
 </Soft><g opacity={.95}><Nerve t={t} x={92} y={1240} k={.74}/></g></g>};

/* ---------- the machine's light ---------- */
/** light that comes down from (x,y): half width a at the lamp, spread q, its bright front at height f; o = strength */
const front=(y:number,a:number,q:number,f:number)=>{const h=a+(f-y)*q;return [h,.17*h]};
export const ScanCone=({id,x,y,a=62,q=.52,f,o=1}:any)=>{const [h,b]=front(y,a,q,f),F=(w:number,s:number)=>`M${f1(x-h*w)},${f1(f)}Q${f1(x)},${f1(f+b*2*w)} ${f1(x+h*w)},${f1(f)}Q${f1(x)},${f1(f+b*2*w+s)} ${f1(x-h*w)},${f1(f)}Z`;
 return <g opacity={o}><linearGradient id={id+'a'} gradientUnits="userSpaceOnUse" x1="0" y1={y} x2="0" y2={f+b}><stop stopColor="#c8fcff" stopOpacity={.95}/><stop offset=".3" stopColor="#2cd0fc" stopOpacity={.3}/><stop offset=".86" stopColor="#2cb8fc" stopOpacity={.14}/><stop offset="1" stopColor="#8cf8ff" stopOpacity={.85}/></linearGradient><g style={{filter:'blur(4px)'}}><path d={`M${f1(x-a)},${y}L${f1(x-h)},${f1(f)}Q${f1(x)},${f1(f+b*2)} ${f1(x+h)},${f1(f)}L${f1(x+a)},${y}Z`} fill={sl(id+'a')}/></g><g style={{filter:'blur(9px)'}}><path d={F(1.04,46)} fill="#2cd8fc"/></g><path d={F(.98,20)} fill="#ffffff"/></g>};

/* ---------- the solved ones ---------- */
/** [x,y,size,form,layer] far > near (`children` of Balloons stand behind the nearest layer); the place round the number and the line of the spoken words stay free. What lies below the horizon (HO) stands on the field and throws a shadow, what lies above it floats */
const HO=528,MANY:V[]=[
 ...N(27).map(i=>{const r=Math.floor(i/9);return [-16+(i%9)*94+(r%2)*47+22*(R('mx'+i)-.5),[542,566,600][r]+8*(R('my'+i)-.5),[.105,.15,.2][r]*(.86+.28*R('ms'+i)),(i*4+r*2)%9,0]}),
 [150,236,.27,0,1],[318,196,.25,6,1],[566,232,.28,7,1],[474,96,.31,5,1],[232,82,.33,2,1],[62,600,.33,3,1],[664,592,.33,4,1],[82,866,.38,5,1],[646,872,.36,0,1],[326,1078,.34,2,1],[500,1088,.32,3,1],[196,1070,.3,4,1],
 [18,732,.52,8,2],[708,738,.5,1,2],[40,118,.58,1,2],[676,96,.62,6,2],[384,1196,.62,7,2],
 [70,1190,.86,6,3],[656,1190,.88,2,3]];
export const Balloons=({id,L=MANY,bk,o=1,wave,children}:any)=>{const at=([x,y,s,,l]:V)=>{const z=1+(1-bk)*[.7,1,1.5,2.1][l];return [360+(x-360)*z,640+(y-640)*z,s*z]};return <g opacity={o}><defs>{N(9).map(v=><g key={v} id={id+'o'+v}><Other id={id+'oo'+v} v={v}/></g>)}{N(9).map(v=><g key={v} id={id+'t'+v}><Tiny v={v}/><path d={OTHER[v].map(([x,y,r])=>ell(x,y,r+1.5)).join('')} fill="#a838d0" opacity={.42}/></g>)}</defs>{L.map((p:V,i:number)=>{const [X,Y,q]=at(p);return p[1]>HO?<ellipse key={i} cx={f1(X+60*q)} cy={f1(Y+172*q)} rx={f1(158*q)} ry={f1(36*q)} fill="#3c14a8" opacity={.5*cl(bk)}/>:null})}{[0,1,2,3].map(j=><g key={j}>{j===3&&children}{L.map((p:V,i:number)=>{const [x,y,,v,l]=p;if(l!==j)return null;const [X,Y,q]=at(p),w=wave?wave(x,y):0;return <use key={i} href={`#${id}${l?'o':'t'}${v}`} transform={`translate(${f1(X)},${f1(Y-26*w)}) scale(${(q*(1+.5*w)).toFixed(3)})`}/>})}</g>)}</g>};
/** the field of the wide picture: hills of tissue at the horizon and the floor of round cells, 1.45 times as large; above it the air of the body with hanging tissue and two vessels at the corners */
const TField=({id,t,bk}:any)=>{const K=(Field as any)({id,t,D:lp(-.4,.02,bk)+.0,H:127,hor:(HO-188)/1.45,hx:640}).props.children;return <g>
 <g transform={`translate(0,${f1(-150*(1-bk))})`}>{[[[-120,380,38],[-30,300,28],[26,220,30],[110,120,26],[250,60,22],[270,-70,30]],[[840,390,38],[750,310,28],[694,220,30],[590,140,26],[430,50,22],[410,-70,30]]].map((P,i)=><Vein key={i} P={P} t={t} s={i+2} n={20} m={5} c={i?['#2c34c4','#3c80f0']:['#6418b0','#c838cc']} b={i?['#b09cff','#5c40d8']:undefined}/>)}<TFingers id={id+'h'} t={t} y={-14} h={70} w={84} c={['#a438dc','#7c28cc','#5820bc']} core="#e858b8" f={-1}/></g>
 <Bit K={K} ix={[2,3,4,5,6]} from={[640,0]} to={[360,188]} k={1.45}/></g>};

export const richtall4:any={
 rt_lock:({l,t,id}:any)=>{const [a=1.07,b=1.65,c=2.77,d=3.97,e=5.55,f=6.97]=l?.cues||[],PX=360,PY=520,
  /* 1: the point of light on her chest, the lens, the way in */
  dot=.2,t1=.34,G0=[236,992],gk=1.2,CH=[G0[0],G0[1]-276*gk],lens=step(t-t1,13,.7),thru=go(t,a-.1,.5),r=lp(lens*204,1040,thru**1.7),LX=lp(lp(CH[0],506,go(t,t1,.34)),PX,thru),LY=lp(lp(CH[1],752,go(t,t1,.34)),PY,thru),inS=lp(.66,1,thru),inside=thru>=1,up=go(t,t1-.08,.4),
  /* 3: capsule: places round the middle of the heap; its first end knocks, then it turns over and the other end knocks, then it lies down */
  A0:V=[590,-40],H1:V=[252,-112],R1:V=[296,34],H2:V=[164,240],W0:V=[150,260],K=2,
  t2=c-.1,h1=c+.17,g1=h1+.23,h2=g1+.15,g2=h2+.26,
  /* 4: the years */
  T1=d-.02,J=[d+.08,d+.36,d+.64],
  /* 5: the machine */
  L0=e-.08,BE=e+.1,BD=.36,E1=BE+BD+.08,E2=E1+.27,f0=f-.4,click=t-E2,
  tb=beat(t,[.12,.42,a-.1,a+.15,b-.05,t2,h1,h2,g2,d-.1,J[0],J[1],J[2]-.1,L0,L0+.3,E1,f0,f0+.3,f],.34,.16),tT=beat(T1,[.12,.42,a-.1,a+.15,b-.05,t2,h1,h2,g2,d-.1,J[0],J[1],J[2]-.1],.34,.16),
  arc=(p:V,q:V,u:number,h:number):V=>[lp(p[0],q[0],u),lp(p[1],q[1],u)-4*h*u*(1-u)],ct=cl((t-E1)/(E2-E1)),ce=ct*ct*(3-2*ct),
  /* before it goes in it draws back once */ wind=S(PI*cl((t-E1+.16)/.16)),
  cp:V=t<h1?arc(A0,H1,cl((t-t2)/(h1-t2))**1.5,20):t<g1?arc(H1,R1,1-(1-(t-h1)/(g1-h1))**2,60):t<h2?arc(R1,H2,((t-g1)/(h2-g1))**1.6,-40):t<g2?arc(H2,W0,1-(1-(t-h2)/(g2-h2))**2,-16):t<E1?[W0[0]+8*wind,W0[1]+14*wind]:arc(W0,[SLOT.x,SLOT.y],ce,46),
  ca=t<h1?lp(-70,-24,(t-t2)/(h1-t2)):t<g1?lp(-24,200,1-(1-(t-h1)/(g1-h1))**1.6):t<h2?lp(200,232,(t-g1)/(h2-g1)):t<E1-.1?lp(232,366,step(t-h2,17,.62)):lp(366,360+SLOT.a,go(t,E1-.1,.3)),
  hit=(T:number)=>{const u=t-T;return u>0&&u<.7?S(u*26)*Math.exp(-7*u):0},hx=-11*hit(h1)-6*hit(h2),hy=6*hit(h1)-11*hit(h2),jolt=click>0?S(click*24)*Math.exp(-8*click):0,lit=click>0?go(t,E2,.1):0,
  pin=step(t-t2-.05,13,.72),
  /* the man */
  ms=.86,mg=[134,997],MG=[mg[0]-190*ms,mg[1]-627*ms],yrs=J.reduce((s,T)=>s+go(t,T+.1,.09)/3,0),wd=[go(t,J[2]+.1,.1),go(t,BE+.1,.3)],mo=go(t,f0-.02,.34),P1=go(t,BE+.02,.26),mt=t<T1?T1+(t-T1)*1.8:T1+Math.max(tb-tT,Math.min(t-T1,.5)),
  SP:V[]=[[-60,176],[56,150],[-20,126],[40,170]],s0=J.filter(T=>t>T+.04).length,sq=s0?go(t,J[s0-1]+.04,.16):1,A=SP[Math.max(0,s0-1)],B=SP[s0],sp:V=[lp(A[0],B[0],sq)+5*shake(tb*.5,2),lp(A[1],B[1],sq)+5*shake(tb*.5,5)],torch=go(t,T1+.02,.1)*(1-go(t,BE-.05,.1)),sr=80*torch*(1+.03*S(tb*31)),toM=(p:V)=>[(p[0]-MG[0])/ms,(p[1]-MG[1])/ms],
  /* the light goes down */
  LP=[PX,196],am=step(t-L0,19,.72)*(1-go(t,f0,.3)),un=go(t,BE,BD)*.35+cl((t-BE)/BD)*.65,yf=lp(-250,250,un),[fh,fb]=front(LP[1],62,.52,PY+yf),beam=t>BE-.05?go(t,BE-.05,.05)*(1-go(t,BE+BD,.14)):0,opn=lp(.3,1,step(t-BE-BD*.72,22,.55)),
  /* 6: we go back */
  bs=step(t-f0,8.5,.86),bk=cl(bs,0,1.1),away=t>f0,HY=lp(PY,704,bk),hsc=lp(1,.76,bk),wave=(x:number,y:number)=>{const u=t-f-.03-Math.hypot(x-360,y-400)/2400;return u>0&&u<.7?.16*S(u*19)*Math.exp(-6.5*u):0},
  ghost=.75*(1-go(t,b,.45)),worry=cl(go(t,h1,.1)*(1-go(t,E2,.12))),qm=step(t-b,17,.6)*(1-go(t,T1-.1,.2)),
  shapeOf=(op:number)=><g><GlossBalls id={id+'he'} L={HERO} P={lit>0?PINK.map(p=>[mix(p[0],'#ffe4b0',.6*lit),mix(p[1],'#ff7484',.35*lit),mix(p[2],'#e02c94',.4*lit)]):PINK}/><g transform={`translate(${SLOT.x},${SLOT.y}) rotate(${SLOT.a}) scale(${lp(.8,1,op).toFixed(3)},${op.toFixed(3)}) rotate(${-SLOT.a}) translate(${-SLOT.x},${-SLOT.y})`}><Slot id={id+'s'} glow={lit}/></g>{click>=0&&<g transform={`translate(${SLOT.x},${SLOT.y})`}><ToyPill id={id+'pin'} a={360+SLOT.a} k={SLOT.k*.97}/></g>}</g>,
  body=`rotate(${f1(1.2*S(tb*.9)*(1-cl(bk))+1.6*jolt)}) scale(${(1+.016*S(tb*2)*(1-cl(bk))+.055*jolt).toFixed(4)})`,
  lec=mix3(mix3(['#b43cd0','#5c24cc','#2c14a0'],['#5c58f0','#3c30cc','#2014a0'],wd[0]),['#58b8a8','#2c58c0','#241ca0'],wd[1]),
  /* the tissue in front: a shelf for the man, it runs down to the ground before us */
  ledge=<TLedge id={id+'le'} t={tb} c={lec}/>,
  girl=(x:number,k:string)=><g transform={`translate(${f1(G0[0]-392*gk)},${f1(G0[1]-700*gk)}) scale(${gk})`}><ToyGirl id={id+k} t={tb} x={x} u={up}/></g>,
  into=`translate(${f1(LX)},${f1(LY)}) scale(${inS.toFixed(3)}) translate(${-PX},${-PY})`,
  world=(k:string)=><g>
   <Shine id={id+k+'back'} t={tb} x={PX} y={PY} r={lp(430,500,un)} c={mix('#f03cc8','#ff5cb4',un)} o={.55+.3*un} heart={.02}/>
   {lit>0&&<Shine id={id+k+'h2'} t={tb} x={PX} y={PY} r={480} c="#ffb43c" o={.8*lit} rays={9}/>}
   <g transform={`translate(${f1(PX+hx)},${f1(PY+hy)}) ${body}`}>{un>=1?shapeOf(opn):<g>{un>0&&shapeOf(opn)}<clipPath id={id+k+'dk'}><path d={un<=0?'M-900,-900H900V900H-900Z':`M-900,${f1(yf)}H${f1(-fh)}Q0,${f1(yf+2*fb)} ${f1(fh)},${f1(yf)}H900V900H-900Z`}/></clipPath><g clipPath={sl(id+k+'dk')}><GlossBalls id={id+k+'da'} L={HERO} P={DARK} sh={['#8c84ff',.4]}/></g></g>}</g>
   {/* mist round the thing: the light drives it away */}{un<1&&FOG.map(([L,col,v],i)=>{const w=go(t,BE+.02+.07*i,.3);return <g key={i} style={{filter:'blur(3px)'}} transform={`translate(${f1(PX+10*S(tb*.7+i*2)+v[0]*330*w)},${f1(PY+v[1]*220*w)})`}><Mist id={id+k+'fg'+i} L={L.map(([x,y,q],j)=>[x,y+4*S(tb*1.2+j),q])} c={col} o={(1-w)*.92}/></g>})}
   {torch>0&&un<=0&&<g transform={`translate(${PX},${PY})`}><radialGradient id={id+k+'sg'} gradientUnits="userSpaceOnUse" cx={sp[0]} cy={sp[1]} r={sr*1.12+1}><stop stopColor="#fff"/><stop offset=".84" stopColor="#fff"/><stop offset="1" stopColor="#000"/></radialGradient><mask id={id+k+'sm'} maskUnits="userSpaceOnUse" x={-700} y={-500} width={1400} height={1000}><path d={ell(sp[0],sp[1],sr*1.2+2)} fill={sl(id+k+'sg')}/></mask><g mask={sl(id+k+'sm')}><path d={HERO.map(([x,y,q])=>ell(x,y,q+30)).join('')} fill="#a82cc8"/>{shapeOf(1)}</g><Shine id={id+k+'sy'} t={tb} x={sp[0]} y={sp[1]} r={sr*2.1+1} c="#ffdc3c" o={.5} heart={.02}/></g>}
   {qm>0&&<g transform={`translate(${f1(PX+hx*1.6)},${f1(PY+4+hy)}) rotate(${f1(3*S(tb*2.2)+8*hit(h1)-8*hit(h2))}) scale(${qm.toFixed(3)})`}><Shine id={id+k+'qs'} t={tb} x={0} y={0} r={230} c="#ff6cd0" o={.5} heart={.02}/><Say y={112} s={330} c="#ffd8f4">?</Say></g>}
  </g>,
  /* pages: each jump of time is one page; it sweeps over him and then lies on the ground */
  REST:V[]=[[420,1128,-9,.95],[236,1180,12,1.05],[560,1166,7,1.05]];
  return <Tall><TGround id={id+'bg'} y={lp(500,704,cl(bk))} c={[mix('#d434b8','#f050b8',Math.max(un,cl(bk))*.8),'#7c1cc0','#2028b0']}/>
   {!inside&&<g transform={`translate(${f1(CH[0])},${f1(CH[1])}) scale(${(1+.3*thru).toFixed(3)}) translate(${f1(-CH[0])},${f1(-CH[1])})`}><TNook id={id+'nk'} t={tb}/><Shine id={id+'hg'} t={tb} x={250} y={600} r={500} c="#ff6cd0" o={.55} heart={.02}/>{(()=>{const w=go(t,dot,.4),R0=.01+760*w;return <><clipPath id={id+'w0'}><path d={'M-90,-90H810V1370H-90Z'+ell(CH[0],CH[1],R0)} clipRule="evenodd"/></clipPath><clipPath id={id+'w1'}><path d={ell(CH[0],CH[1],R0)}/></clipPath>{w<1&&<g clipPath={sl(id+'w0')}>{girl(0,'g')}</g>}{w>0&&<g clipPath={sl(id+'w1')}>{girl(1,'gx')}</g>}{w>0&&w<1&&<circle cx={CH[0]} cy={CH[1]} r={R0} fill="none" stroke="#5ce8ff" strokeWidth={16*(1-w)} opacity={.8*(1-w)}/>}</>})()}
    {t>dot&&<><path d={`M${f1(CH[0])},${f1(CH[1])}L${f1(LX)},${f1(LY)}`} {...RD} stroke="#ffcc28" strokeWidth={11}/><Shine id={id+'ds'} t={tb} x={CH[0]} y={CH[1]} r={120} c="#ffcc28" o={.9*go(t,dot,.15)}/><circle cx={CH[0]} cy={CH[1]} r={20+3*S(tb*9)} fill="#fff07c"/></>}</g>}
   {lens>0&&!inside&&<g><clipPath id={id+'ln'}><path d={ell(LX,LY,Math.max(1,r))}/></clipPath><g clipPath={sl(id+'ln')}><TGround id={id+'lg'} x={LX} y={LY} r={760} c={['#d434b8','#7c1cc0','#2028b0']}/><g transform={into}><Folds id={id+'fa'} t={tb}/></g>{ghost>0&&<g opacity={ghost*.45*thru}>{girl(1,'gg')}</g>}<g transform={into}>{world('a')}{ledge}</g><path d={`M${f1(LX-r*.78)},${f1(LY-r*.2)}A${f1(r*.8)},${f1(r*.8)} 0 0 1 ${f1(LX-r*.3)},${f1(LY-r*.74)}`} {...RD} stroke="#ffffff" strokeWidth={16} opacity={.4*(1-thru)}/></g><circle cx={LX} cy={LY+6} r={Math.max(1,r)} fill="none" stroke="#ff7c34" strokeWidth={22}/><circle cx={LX} cy={LY} r={Math.max(1,r)} fill="none" stroke="#ffd43c" strokeWidth={18}/></g>}
   {inside&&<g>{bk<.42&&<g opacity={cl(1-bk*2.4)}><Folds id={id+'fb'} t={tb}/></g>}{ghost>0&&<g opacity={ghost*.45}>{girl(1,'gg')}</g>}
    {away?<><g opacity={cl(bk*3)}><TField id={id+'fi'} t={tb} bk={cl(bk)}/></g><Balloons id={id+'mb'} bk={bk} o={go(t,f0,.14)} wave={wave}><g>{bk>.8&&<CellPal id={id+'fp'} t={tb} x={300} y={1126-7*Math.abs(S(tb*3))} k={.84*cl(bk*6-4.8,.05,1)} look={[.5,-.8]} c={['#e8c4ff','#b070fc','#6c2cd0']}/>}</g></Balloons><Shine id={id+'hh'} t={tb} x={PX} y={HY} r={lp(480,330,cl(bk))} c="#ffb43c" o={.85} heart={.05} rays={9}/><g transform={`translate(${PX},${f1(HY-26*wave(PX,HY))}) scale(${(hsc*(1+.4*wave(PX,HY))).toFixed(4)}) ${body}`}>{shapeOf(1)}</g></>:world('b')}</g>}
   {beam>0&&<ScanCone id={id+'sc'} x={LP[0]} y={LP[1]} f={PY+yf} o={beam}/>}
   {click>0&&click<.3&&!away&&N(12).map(i=>{const w=i*PI/6+.2,r0=240+130*(1-Math.exp(-9*click));return <path key={i} d={`M${f1(PX+C(w)*r0)},${f1(PY+S(w)*r0)}l${f1(C(w)*40)},${f1(S(w)*40)}`} {...RD} stroke={['#fff07c','#ff9428','#5ce8ff'][i%3]} strokeWidth={19*(1-click/.3)}/>})}
   {/* the two from the right */}{t>c&&t<E1&&<path d={`M505,880L${f1(lp(505,PX+cp[0],cl(step(t-g2+.02,24,.9))))},${f1(lp(880,PY+cp[1],cl(step(t-g2+.02,24,.9))))}`} {...RD} stroke="#ff9c34" strokeWidth={8} opacity={go(t,g2-.02,.05)}/>}
   {t>c&&<Plate id={id+'p2'} x={505} y={880} w={300} c={INK.orange} on={step(t-c,20,.7)} off={go(t,E1-.1,.16)}>MEDICINE</Plate>}
   {t>t2&&mo<1&&<CellPal id={id+'cp'} t={tb} x={lp(820,622,pin)+240*mo} y={678-34*Math.abs(hit(h1))-46*(click>0?S(PI*cl(click/.26)):0)} k={1.12} look={[cl((PX+cp[0]-622)/160,-1,1),cl((PY+cp[1]-678)/140,-1,1)]} w={worry}/>}
   {t>t2&&click<0&&<g transform={`translate(${f1(PX+cp[0])},${f1(PY+cp[1])})`}><Shine id={id+'ps'} t={tb} x={0} y={0} r={215} c="#ff9c3c" o={.45} heart={.02}/><ToyPill id={id+'p'} a={ca} k={lp(K,SLOT.k*.97,ce)}/></g>}
   {[h1,h2].map((T,j)=>{const u=t-T,[x,y]=j?[H2[0]-78,H2[1]-100]:[H1[0]-116,H1[1]+52];return u>0&&u<.26&&<g key={j}>{N(6).map(i=>{const w=(j?-2.2:-2.4)+i*.62-(j?.9:.6),r0=34+110*(1-Math.exp(-10*u));return <path key={i} d={`M${f1(PX+x+C(w)*r0)},${f1(PY+y+S(w)*r0)}l${f1(C(w)*32)},${f1(S(w)*32)}`} {...RD} stroke={i%2?'#ffe44c':'#ff9cd8'} strokeWidth={17*(1-u/.26)}/>})}</g>})}
   {/* the ground before us with the man on his shelf */}{inside&&mo<1&&<g transform={`translate(${f1(-90*mo)},${f1(420*mo)})`}>{t>T1-1&&<g opacity={go(t,T1-.1,.25)}><radialGradient id={id+'ma'}><stop stopColor={mix(mix('#ff7c3c','#1c2cc8',wd[0]),'#1cc474',wd[1])} stopOpacity={.75}/><stop offset="1" stopColor={mix(mix('#c82c8c','#1420a8',wd[0]),'#0c8c7c',wd[1])} stopOpacity={0}/></radialGradient><ellipse cx={130} cy={800} rx={210} ry={240} fill={sl(id+'ma')}/></g>}{ledge}
    {REST.map(([x,y,g,s],i)=>{const u=cl((t-J[i]-.2)/.16);return u>0&&<g key={i} transform={`translate(${f1(lp(-60,x,u))},${f1(lp(1010,y,u)-60*S(PI*u))}) rotate(${f1(g-150*(1-u))}) scale(${f1(s)},${(s*.62).toFixed(2)})`} opacity={.92}><Leaf i={i+1} id={id+'lg'+i}/></g>})}
    <g transform={`translate(${f1(-130+300*go(t,b+.1,.4)+46*Math.max(0,t-J[0]))},1056) scale(1.7)`}><Snail id={id+'sn'} t={t*1.6} x={0} y={0}/></g>
    {t>T1-1&&<g transform={`translate(${f1(MG[0])},${f1(MG[1])}) scale(${ms})`}><SeekerMan id={id+'m'} t={mt} q={yrs} P={toM([PX+lp(sp[0],-60,P1),PY+lp(sp[1],20,P1)])} awe={go(t,BE+.1,.26)} k1={go(t,BE+.1,.26)} k2={go(t,BE+.13,.3)} T1={T1} on={torch} sr={sr/ms} wd={wd}/></g>}
    {J.map((T,i)=>{const u=(t-T+.05)/.27;return u>0&&u<1&&<g key={i} transform={`translate(${f1(lp(860,-190,u))},${f1(lp(560,800,u)-90*S(PI*u))}) rotate(${f1(-30+60*u)}) scale(2.7,${(2.7*(.8+.2*C(u*9))).toFixed(2)})`}><Leaf i={i+1} id={id+'lf'+i}/></g>})}</g>}
   {/* one near thing at the edge: a vessel, cropped, with three red cells that watch */}{inside&&bk<1&&<g opacity={cl(1-bk)} transform={`translate(${f1(-560+8*S(tb*.7)+60*cl(bk))},${f1(566+6*S(tb*.9)+90*cl(bk))})`}><NearVessel t={tb}/></g>}
   {/* the machine */}
   {am>.005&&<g transform={`translate(${f1(LP[0])},${f1(LP[1]-(1-am)*420)}) rotate(-48) scale(1.24)`}><ScanLamp id={id+'sa'} t={tb} on={.4+.6*go(t,BE-.05,.06)}/></g>}
   {/* names */}
   <Plate id={id+'p1'} x={360} y={148-140*go(t,L0-.04,.16)} w={336} c={INK.pink} on={step(t-a,20,.7)} off={go(t,L0-.04,.16)} to={[330,330]} sub="inside her body">PROTEIN</Plate>
   <Plate id={id+'p3'} x={584} y={250} w={124} c={INK.cyan} on={step(t-e,20,.7)} off={go(t,f0,.18)} to={[446,176]}>AI</Plate>
   {t>f-.04&&<g transform={`translate(360,392) scale(${(.6+.4*step(t-f+.04,19,.55)).toFixed(3)})`}><Say y={0} s={108} c="#ffffff">200,000,000</Say><Say y={66} s={50} c="#ffe48c">protein shapes predicted</Say></g>}</Tall>},
};
export const richtall4Colors:any={rt_lock:'#ff4ca8'};
