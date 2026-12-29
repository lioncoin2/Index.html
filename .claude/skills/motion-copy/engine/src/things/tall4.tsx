/** Phone picture of the film "100 years" (720 x 1280, `<Tall>`), from the approved wide picture h_lock (`bright4.tsx`): same pieces, colours, people and words, composed tall. `cues` = protein, shape, drugs, months, AI, million.
 * t_lock: the girl stands large, a lens grows out of her chest, we go in > the heap of round balls, "?" and PROTEIN > the capsule and its small sad pal come from the right, two knocks in vain > the man with the torch below left: three jumps of time, each one a page that sweeps over him, his beard has grown behind it and the page lies on the ground > the lamp comes straight from above, its light goes down through the heap, the slot opens, the capsule slips in > we go back: solved shapes to every edge, 200,000,000.
 * Movement: everything that idles runs on `beat`, so the picture rests between the events; in the rest before "AI" only the snail lives. Pieces to use again: SunkBit (one thing cut out of a finished room), ScanCone (light that comes down with a bright front), Balloons (shapes that come in from the edges when the camera goes back). */
import React from 'react';
import {Tall,R,go,mix,Say,beat} from './kit';
import {step,life,shake} from './act';
import {oneLine} from './bodies';
import {soft} from './parts';
import {INK,Soft,Shine,Ground,Close} from './bright';
import {HERO,SLOT,PINK,DARK,GlossBalls,ToyPill,Slot,Vessel,Drift,Villi,CellPal,Mist,FOG,Plate,Leaf,ScanLamp,ToyGirl,Nook,SeekerMan,Snail,Other,Tiny} from './bright4';
type V=number[];
const S=Math.sin,C=Math.cos,PI=Math.PI,N=(n:number)=>Array.from({length:Math.max(0,n)},(_,i)=>i),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,f1=(v:number)=>v.toFixed(1),sl=(i:string)=>`url(#${i})`;
const RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const},ell=(x:number,y:number,a:number,b=a)=>`M${f1(x-a)},${f1(y)}a${f1(a)},${f1(b)} 0 1 0 ${f1(2*a)},0a${f1(a)},${f1(b)} 0 1 0 ${f1(-2*a)},0Z`;
const mix3=(a:string[],b:string[],k:number)=>a.map((c,i)=>mix(c,b[i],k));

/** `Ground` for a tall stage: the light is a tall oval */
const TGround=({x=360,y=520,r=820,...q}:any)=><g transform="scale(.72,1.7)"><Ground x={x/.72} y={y/1.7} r={r} {...q}/></g>;
/** one thing out of a finished room: box [x,y,w,h] in the room, to = place of the middle of its foot, k = size */
export const SunkBit=({id,box:[x,y,w,h],to,k=1,children}:any)=><g transform={`translate(${f1(to[0])},${f1(to[1])}) scale(${k}) translate(${-(x+w/2)},${-(y+h)})`}><clipPath id={id}><rect x={x} y={y} width={w} height={h}/></clipPath><g clipPath={sl(id)}>{children}</g></g>;
/** the child's room, stood up for a tall picture */
const TNook=({id,t}:any)=>{const n=<Nook t={t}/>;return <g><SunkBit id={id+'1'} box={[190,40,94,570]} to={[72,960]} k={1.42}>{n}</SunkBit><SunkBit id={id+'2'} box={[936,-12,148,130]} to={[588,172]} k={1.5}>{n}</SunkBit><SunkBit id={id+'3'} box={[646,66,218,198]} to={[552,460]} k={1.22}>{n}</SunkBit><SunkBit id={id+'4'} box={[926,184,308,140]} to={[566,692]} k={.94}>{n}</SunkBit>
 <path d="M-20,948Q360,914 740,944V1300H-20Z" fill="#4420bc"/><path d="M60,1130Q360,1040 660,1130Q700,1230 360,1240Q20,1230 60,1130Z" fill="#5428cc"/><path d="M110,1136Q360,1070 610,1136Q640,1206 360,1212Q80,1206 110,1136Z" fill="#4c22c4"/>
 <SunkBit id={id+'5'} box={[540,440,162,146]} to={[474,952]} k={1.15}>{n}</SunkBit><SunkBit id={id+'6'} box={[984,518,196,106]} to={[614,982]} k={1.1}>{n}</SunkBit><g transform="translate(720,0) scale(-1,1)"><SunkBit id={id+'7'} box={[540,440,162,172]} to={[110,1346]} k={2}>{n}</SunkBit></g></g>};

/* ---------- inside of the body, tall ---------- */
const NEAR:V[][]=[[[-60,196,44],[110,232,34],[300,196,40],[470,250,28],[610,226,38],[790,290,46]],[[800,470,46],[706,560,34],[676,690,27],[712,830,34],[672,960,27],[760,1080,44]],[[-70,470,46],[10,560,34],[44,690,27],[8,820,36],[60,930,27],[-60,1040,48]]],
 FAR:V[][]=[[[-60,690,18],[180,790,13],[400,740,19],[580,830,13],[790,770,18]],[[150,-40,16],[216,90,12],[130,330,18],[190,520,12],[140,860,18],[230,1180,14]],[[560,-40,18],[530,120,13],[600,360,18],[560,640,12],[610,980,18]]];
const Folds=({id,t}:any)=><g style={{filter:'blur(2.4px)'}}><Villi id={id+'v1'} t={t} y={44} h={96} w={78} x1={780} c={['#8c24c8','#5c18b4']} f={-1}/><Villi id={id+'v2'} t={t+3} y={985} h={118} w={96} x1={780} c={['#8428cc','#4c1cb8']}/><g opacity={.7}>{FAR.map((P,i)=><Vessel key={i} P={P} t={t} s={i+4} v={.03} n={18} o={.35} c={['#6c1cb4','#a42cc4']}/>)}</g><Drift id="dr" t={t} n={20}/><g transform="translate(-300,600)"><Drift id="ds" t={t} n={20}/></g><Villi id={id+'v3'} t={t+1} y={1120} h={96} w={70} x1={780} c={['#6428d0','#301cac']}/>{NEAR.map((P,i)=><Vessel key={i} P={P} t={t} s={i} c={i===1?['#2c28bc','#3470ec']:undefined}/>)}</g>;

/* ---------- the machine's light ---------- */
/** light that comes down from (x,y): half width a at the lamp, spread q, its bright front at height f; o = strength */
const front=(y:number,a:number,q:number,f:number)=>{const h=a+(f-y)*q;return [h,.17*h]};
export const ScanCone=({id,x,y,a=62,q=.52,f,o=1}:any)=>{const [h,b]=front(y,a,q,f),F=(w:number,s:number)=>`M${f1(x-h*w)},${f1(f)}Q${f1(x)},${f1(f+b*2*w)} ${f1(x+h*w)},${f1(f)}Q${f1(x)},${f1(f+b*2*w+s)} ${f1(x-h*w)},${f1(f)}Z`;
 return <g opacity={o}><linearGradient id={id+'a'} gradientUnits="userSpaceOnUse" x1="0" y1={y} x2="0" y2={f+b}><stop stopColor="#c8fcff" stopOpacity={.95}/><stop offset=".3" stopColor="#2cd0fc" stopOpacity={.3}/><stop offset=".86" stopColor="#2cb8fc" stopOpacity={.14}/><stop offset="1" stopColor="#8cf8ff" stopOpacity={.85}/></linearGradient><g style={{filter:'blur(4px)'}}><path d={`M${f1(x-a)},${y}L${f1(x-h)},${f1(f)}Q${f1(x)},${f1(f+b*2)} ${f1(x+h)},${f1(f)}L${f1(x+a)},${y}Z`} fill={sl(id+'a')}/></g><g style={{filter:'blur(9px)'}}><path d={F(1.04,46)} fill="#2cd8fc"/></g><path d={F(.98,20)} fill="#ffffff"/></g>};

/* ---------- the solved ones ---------- */
/** [x,y,size,form] far > near; the place round the number and the line of the spoken words stay free */
const MANY:V[]=[
 ...N(46).map(i=>[30+(i%6)*132+50*(R('mx'+i)-.5)+(Math.floor(i/6)%2)*60,24+Math.floor(i/6)*92+(i>=18?400:0)+36*(R('my'+i)-.5),.15+.07*R('ms'+i),(i*4+Math.floor(i/6)*2)%9,0]).filter(p=>p[1]<262||p[1]>540&&p[1]<900),
 [150,236,.27,0,1],[318,196,.25,6,1],[566,232,.28,7,1],[474,96,.31,5,1],[232,82,.33,2,1],[62,560,.33,3,1],[664,556,.33,4,1],[82,866,.38,5,1],[646,880,.36,0,1],[326,1078,.34,2,1],[500,1088,.32,3,1],[196,1070,.3,4,1],
 [18,712,.52,8,2],[708,724,.5,1,2],[40,118,.58,1,2],[676,96,.62,6,2],[384,1196,.62,7,2],
 [70,1190,.86,6,3],[656,1190,.88,2,3]];
export const Balloons=({id,L=MANY,bk,o=1,wave}:any)=><g opacity={o}><defs>{N(9).map(v=><g key={v} id={id+'o'+v}><Other id={id+'oo'+v} v={v}/></g>)}{N(9).map(v=><g key={v} id={id+'t'+v}><Tiny v={v}/></g>)}</defs>{[0,1,2,3].map(j=><g key={j} opacity={[.62,1,1,1][j]} style={j?undefined:{filter:'blur(1.6px)'}}>{L.map(([x,y,s,v,l]:V,i:number)=>{if(l!==j)return null;const z=1+(1-bk)*[.7,1,1.5,2.1][l],w=wave?wave(x,y):0;return <use key={i} href={`#${id}${l?'o':'t'}${v}`} transform={`translate(${f1(360+(x-360)*z)},${f1(640+(y-640)*z-26*w)}) scale(${(s*z*(1+.5*w)).toFixed(3)})`}/>})}</g>)}</g>;

export const tall4:any={
 t_lock:({l,t,id}:any)=>{const [a=1.07,b=1.65,c=2.77,d=3.97,e=5.55,f=6.97]=l?.cues||[],PX=360,PY=520,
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
  ledge=<><Soft id={id+'le'} d={soft([[-90,980],[40,984],[150,984],[232,1000],[288,1040],[400,1074],[560,1064],[820,1090],[820,1420],[-90,1420]],true)} c={lec} l={[.3,-1]} g={14}/><path d="M70,1040h.1M196,1108h.1M36,1196h.1M560,1230h.1M640,1126h.1M330,1238h.1" {...RD} stroke={mix(lec[0],lec[1],.65)} strokeWidth={24}/></>,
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
   {inside&&<g>{bk<.98&&<g opacity={cl(1-bk)}><Folds id={id+'fb'} t={tb}/></g>}{ghost>0&&<g opacity={ghost*.45}>{girl(1,'gg')}</g>}
    {away?<><g opacity={cl(bk)}><Drift id="dz" t={tb} n={14} v={8} k={.7}/></g><Balloons id={id+'mb'} bk={bk} o={go(t,f0,.14)} wave={wave}/><Shine id={id+'hh'} t={tb} x={PX} y={HY} r={lp(480,330,cl(bk))} c="#ffb43c" o={.85} heart={.05} rays={9}/><g transform={`translate(${PX},${f1(HY-26*wave(PX,HY))}) scale(${(hsc*(1+.4*wave(PX,HY))).toFixed(4)}) ${body}`}>{shapeOf(1)}</g></>:world('b')}</g>}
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
   {/* one near thing at the edge, out of focus */}{inside&&bk<1&&<g opacity={cl(1-bk)} transform={`translate(${f1(8*S(tb*.7)+60*cl(bk))},${f1(6*S(tb*.9)+90*cl(bk))})`}><Close d={oneLine([[430,1330,44],[520,1258,38],[640,1220,48],[770,1130,46]])} c="#28149c" b={9}/><Close d={oneLine([[440,1318,13],[528,1246,11],[646,1206,16],[770,1114,15]])} c="#4c30cc" b={9}/></g>}
   {/* the machine */}
   {am>.005&&<g transform={`translate(${f1(LP[0])},${f1(LP[1]-(1-am)*420)}) rotate(-48) scale(1.24)`}><ScanLamp id={id+'sa'} t={tb} on={.4+.6*go(t,BE-.05,.06)}/></g>}
   {/* names */}
   <Plate id={id+'p1'} x={360} y={148-140*go(t,L0-.04,.16)} w={336} c={INK.pink} on={step(t-a,20,.7)} off={go(t,L0-.04,.16)} to={[330,330]} sub="inside her body">PROTEIN</Plate>
   <Plate id={id+'p3'} x={584} y={250} w={124} c={INK.cyan} on={step(t-e,20,.7)} off={go(t,f0,.18)} to={[446,176]}>AI</Plate>
   {t>f-.04&&<g transform={`translate(360,392) scale(${(.6+.4*step(t-f+.04,19,.55)).toFixed(3)})`}><Say y={0} s={108} c="#ffffff">200,000,000</Say><Say y={66} s={50} c="#ffe48c">protein shapes predicted</Say></g>}</Tall>},
};
export const tall4Colors:any={t_lock:'#ff4ca8'};
