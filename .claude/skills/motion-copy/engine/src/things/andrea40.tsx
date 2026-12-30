import React from 'react';
import {Full,go,mix,Say,blinkK} from './kit';
import {Field,Disc,TownMass} from './calm';
import {elbowOf} from './grasp';
import {undress} from './andrea1';
import {SeatBoss} from './andrea14';
import {TitleTags} from './andrea15';
import {Boss,BossHat,BossCoat as BossCoatArt,NameTag,Officer,OfficerHead,Andrea,Clerk,CoinMan,STRIDE,CAST} from './andreacast';
/** THE BORROWED NAME, part 40, first two minutes in the order of the audio, calm places: tw_easy, tw_hotel, tw_title.
 * The people are the cast's own; where a hand has to do something the cast has no pose for, the figure's OWN arm is moved (armed). */
const S=Math.sin,PI=Math.PI,D2=PI/180,f1=(v:number)=>String(Math.round(v*10)/10),lp=(a:number,b:number,k:number)=>a+(b-a)*k,cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),ez=(k:number)=>{k=cl(k);return k*k*(3-2*k)},N=(n:number)=>Array.from({length:n},(_,i)=>i),RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const};
const el=(x:number,y:number,a:number,b=a)=>`M${f1(x-a)},${f1(y)}a${f1(a)},${f1(b)} 0 1 1 ${f1(2*a)},0a${f1(a)},${f1(b)} 0 1 1 ${f1(-2*a)},0Z`,bx=(x:number,y:number,w:number,h:number,r=8)=>`M${f1(x+r)},${f1(y)}h${f1(w-2*r)}q${r},0 ${r},${r}v${f1(h-2*r)}q0,${r} ${-r},${r}h${f1(-(w-2*r))}q${-r},0 ${-r},${-r}v${f1(-(h-2*r))}q0,${-r} ${r},${-r}Z`;
const Zoom=({at,children}:any)=><g transform={`translate(640,360) scale(${at[2].toFixed(4)}) translate(${f1(-at[0])},${f1(-at[1])})`}>{children}</g>;
/** walk the drawn tree; fn returns a new element, or undefined to go on into its children */
const remap=(e:any,fn:(e:any)=>any):any=>{if(Array.isArray(e))return e.map(q=>remap(q,fn));if(!React.isValidElement(e))return e;const r=fn(e);if(r!==undefined)return r;const k=(e.props as any).children;if(k===undefined)return e;const q=React.Children.toArray(remap(Array.isArray(k)?k:[k],fn));return React.cloneElement(e,undefined,...(q.length?q:[null]))};
/** move the arms of a drawn figure: the arms come in the order far, near; each mod = {to:[x,y] wrist, k 0..1 on the way, side, h shape, tu, m, held} */
const armed=(tree:any,l:number[],far?:any,near?:any)=>{let n=0;return remap(tree,(e:any)=>{if(!e.props||!('A' in e.props))return undefined;const q=n++?near:far;if(!q)return e;const A=e.props.A,k=ez(q.k??1),b=[lp(A.b[0],q.to[0],k),lp(A.b[1],q.to[1],k)],sh=[A.s[0],A.s[1]-(q.up??0)*k],o=q.e?[lp(A.e[0],q.e[0],k),lp(A.e[1],q.e[1],k)]:k>.02?elbowOf(sh,b,l[0],l[1],q.side??-1):A.e,a=Math.atan2(b[1]-o[1],b[0]-o[0])/D2;return React.cloneElement(e,{held:q.held??e.props.held,A:{...A,s:sh,b,e:k>.02?o:A.e,a,h:k>.45?(q.h??A.h):A.h,tu:lp(A.tu,q.tu??0,k),m:k>.45?(q.m??A.m):A.m}})})};
const navy=CAST.navy as any,isCap=(q:any)=>{const p=q.props||{};return navy.includes(p.fill)||navy.includes(p.stroke)||p.fill===CAST.sun[1]||p.fill===CAST.sun[2]};
/** the officer's cap slips back on the head (slip 0..1) */
const slipCap=(tree:any,slip:number)=>slip<=0?tree:remap(tree,(e:any)=>{if(e.type!==OfficerHead)return undefined;const head=(OfficerHead as any)(e.props),cap=React.Children.toArray(head.props.children).filter((q:any)=>React.isValidElement(q)&&isCap(q));return React.cloneElement(head,{key:'h'},undress(React.Children.toArray(head.props.children),isCap),<g key="cap" transform={`translate(${f1(-18*slip)},${f1(-6*slip)}) rotate(${f1(-25*slip)} -50 -40)`}>{cap}</g>)});
const Shadow=({x,y,w,c='#0c0850'}:any)=><path d={el(x,y,w,w*.13)} fill={c} opacity={.45}/>;
const Key=()=><g><path d="M-4,0H40" {...RD} stroke="#ffd02c" strokeWidth={11}/><path d="M28,2v14M40,2v10" {...RD} stroke="#ffd02c" strokeWidth={8}/><circle cx={-14} cy={0} r={15} {...RD} stroke="#ffd02c" strokeWidth={10}/></g>;
const Puffs=({x,y,u}:any)=>u>0&&u<.5?<g opacity={1-u*2}>{N(5).map(i=><circle key={i} cx={f1(x+Math.cos(i*1.25-2.4)*(22+80*u))} cy={f1(y+Math.sin(i*1.25-2.4)*(18+60*u))} r={f1(9*(1-u))} fill="#d8ecff"/>)}</g>:null;

/* ---------------------------------------------------------------- tw_easy */
/** one pair of handcuffs, 0,0 = the hand that holds the first ring */
const Cuffs=({a=0,t=0}:any)=><g transform={`rotate(${f1(a)})`}><path d="M6,14Q20,34 40,32" {...RD} stroke="#38d8d0" strokeWidth={9} strokeDasharray="2 14"/><circle cx={0} cy={0} r={27} {...RD} stroke="#a4fcf0" strokeWidth={13}/><g transform={`translate(52,${f1(36+3*S(t*3))})`}><circle r={27} {...RD} stroke="#a4fcf0" strokeWidth={13}/><path d="M19,19a27,27 0 0 1 -38,0" {...RD} stroke="#38d8d0" strokeWidth={13}/><circle cx={0} cy={27} r={6} fill="#14789c"/></g><path d="M19,-19a27,27 0 0 1 0,38" {...RD} stroke="#38d8d0" strokeWidth={13}/></g>;
/** a big coin with a face and a small hat; it looks towards look */
const BigCoin=({id,x,y,r,t,look,hat=0,lean=0,i=0}:any)=>{const o=blinkK(t,id+i,3.2+i*.3),[lx,ly]=look,eye=(ex:number)=><g key={ex}><ellipse cx={ex} cy={-14} rx={19} ry={f1(23*(.12+.88*o))} fill="#fffdf0"/>{o>.3&&<circle cx={f1(ex+lx*8)} cy={f1(-14+ly*10)} r={10} fill="#3c1478"/>}</g>;
 return <g data-fg="1" transform={`translate(${f1(x)},${f1(y)}) rotate(${f1(lean)}) scale(${(r/100).toFixed(3)})`}><circle r={100} fill="#f08c1c"/><circle cx={-7} cy={-5} r={92} fill="#ffc824"/><circle cx={-7} cy={-5} r={74} {...RD} stroke="#ffec7c" strokeWidth={8}/>{eye(-34)}{eye(20)}<path d="M-56,-50Q-36,-52 -18,-40M4,-40Q22,-52 44,-50" {...RD} stroke="#a83c1c" strokeWidth={10}/><path d={i%3===0?'M-30,34Q-6,48 18,34':i%3===1?'M-26,40Q-6,30 16,40':'M-24,36H12'} {...RD} stroke="#a82c3c" strokeWidth={9}/>
  {hat===1&&<g transform="translate(-6,-86) rotate(-8)"><BossHat s={.68}/></g>}{hat===2&&<g transform="translate(-4,-88) rotate(9)"><path d="M-52,4C-60,-70 54,-72 52,4Z" fill="#28b86c"/><path d="M-78,0Q0,30 78,0Q76,20 0,24Q-76,20 -78,0Z" fill="#54e08c"/><path d="M-52,-12Q0,2 52,-12V4Q0,16 -52,4Z" fill="#ff5cac"/></g>}</g>};
const easy=({l,t:now,id}:any)=>{const [,c1=4.39]=l?.cues||[],cut=Math.max(2.4,c1-1.8);
 if(now<cut){const t=now*3.65/cut;const shut=ez((t-.35)/.65),bang=t>1?Math.exp(-(t-1)*9)*S((t-1)*50):0,turn=go(t,1.15,.35),
   keyOn=1-go(t,1.6,.3),wipe=go(t,1.75,.3)*(1-go(t,2.55,.25)),sw=S((t-1.9)*9),dust=go(t,2.65,.25)*(1-go(t,3.45,.2)),cp=S((t-2.75)*13),
   X=872,Y=660,s=.74,
   gx=lp(-520,0,shut)+5*bang,
   far=dust>0?{to:[92,-330+24*cp],k:dust,h:'open',tu:-20,side:-1}:{to:[166,-372],k:go(t,.2,.3)*keyOn,h:'rest',tu:lp(0,0,turn),held:keyOn>.6?<g transform={`rotate(${f1(-70*turn)})`}><Key/></g>:undefined},
   near=dust>0?{to:[70,-318-24*cp],k:dust,h:'open',tu:-25,side:1}:{to:[66+9*sw,-500-7*sw],k:wipe,h:'open',tu:-105,side:1};
  return <Full><Field id={id+'a'} c={['#101a70','#1c34a8','#2c58c8']}/><Zoom at={[640,360,1]}>
   <Disc x={1110} y={210} r={66} c="#ffd87c" h="#ffb45c" o={.2}/><path d="M1110,-40V150" {...RD} stroke="#3c78e0" strokeWidth={12}/><path d="M1050,190C1060,120 1160,120 1170,190Z" fill="#ff7c5c"/>
   <path d="M-40,640H1320V760H-40Z" fill="#182884"/><path d="M-40,640H1320V652H-40Z" fill="#4c80e8"/>
   {/* the cell */}<path d="M40,660V120Q40,40 120,40H640Q720,40 720,120V660Z" fill="#3458c0"/><path d="M650,46Q720,56 720,120V660H668V120Q668,70 650,46Z" fill="#26409c"/>
   <path d="M110,640V300C110,160 210,110 380,110C550,110 650,160 650,300V640Z" fill="#141c6c"/><path d="M110,640L170,570H590L650,640Z" fill="#222c84"/>
   <path d={bx(470,190,100,100,44)} fill="#8cc8ff"/><path d="M520,190V290M470,240H570" {...RD} stroke="#26409c" strokeWidth={10}/>
   <path d={bx(190,516,360,30,13)} fill="#ff8c3c"/><path d="M220,546V624M520,546V624" {...RD} stroke="#d8642c" strokeWidth={20}/>
   <SeatBoss id={id+'sb'} t={t} x={330} y={500} s={.62} tag={0} cold={1} look={t<1.3?[.9,-.1]:[.3,.5]} lid={.25+.2*go(t,1.3,.4)}/>
   <clipPath id={id+'g'}><path d="M110,644V300C110,160 210,110 380,110C550,110 650,160 650,300V644Z"/></clipPath>
   <g clipPath={`url(#${id}g)`}><g transform={`translate(${f1(gx)},0)`}>{[140,226,476,560,640].map(x=><g key={x}><path d={`M${x},90V660`} {...RD} stroke="#48d8e8" strokeWidth={20}/><path d={`M${x+5},90V660`} {...RD} stroke="#2090c8" strokeWidth={8}/></g>)}<path d="M100,168H650M100,590H650" {...RD} stroke="#48d8e8" strokeWidth={22}/></g></g>
   {/* the lock */}<path d={bx(622,348,84,104,22)} fill="#ff6458"/><path d={bx(676,354,30,92,14)} fill="#d8347c"/><circle cx={656} cy={390} r={13} fill="#3c0c5c"/><path d="M656,392V420" {...RD} stroke="#3c0c5c" strokeWidth={10}/>
   <Puffs x={664} y={336} u={t-1.45}/>
   <Shadow x={X-6} y={Y+2} w={124}/>{armed(Officer({id:id+'o',t,who:0,x:X,y:Y,s,f:-1,look:t<1.6?[.9,.2]:t<2.6?[.3,-.3+.1*sw]:t<3.3?[.5,.8]:[.2,-.2]}),[84,78],far,near)}
   {wipe>.6&&[0,1].map(i=>{const q=((t-1.9)*1.3+i*.5)%1;return t>1.9&&<path key={i} transform={`translate(${f1(X+10+i*34+22*q)},${f1(Y-548*s+44*q*q)})`} d="M0,-11C9,3 7,11 0,11C-7,11 -9,3 0,-11Z" fill="#8cdcff" opacity={1-q}/>})}
   {dust>.5&&[2.9,3.25].map(a=><Puffs key={a} x={X-66} y={Y-236} u={t-a}/>)}
  </Zoom></Full>}
 // he turns round: the mountain
 const t=now,turn=ez((t-cut-.35)/.34),sx=Math.cos(turn*PI),f=turn<.5?-1:1,sq=Math.max(.12,Math.abs(sx)),dr=ez((t-cut-.5)/Math.max(.9,c1-cut-.6)),
  at=[lp(340,640,dr),lp(456,360,dr),lp(1.5,1,dr)],toCuffs=go(t,c1-.05,.25),up=go(t,c1+.45,.3),slip=ez((t-c1-.55)/.45),lean=go(t,c1,.9),
  X=262,Y=670,s=.69,look=t<cut+.7?[.4,0]:up>0?[lp(.6,.9,up),lp(.9,-.9,up)]:[lp(.7,.6,toCuffs),lp(-.3,.9,toCuffs)],
  C:number[][]=[[600,570,92],[775,592,78],[945,562,108],[1150,588,86],[690,424,82],[850,390,74],[1045,394,98],[915,226,88],[1185,420,76]],HAT=[1,0,2,1,2,1,0,1,2];
 return <Full><Field id={id+'b'} c={['#0c1460','#182a94','#2c50bc']}/><Zoom at={at}>
  <Disc x={1180} y={90} r={58} c="#ffd87c" h="#ffb45c" o={.2}/>
  <path d="M380,700C470,610 520,500 600,410C650,340 700,330 750,260C810,160 850,60 930,50C1010,50 1040,180 1110,260C1180,330 1240,340 1300,450C1350,540 1420,620 1500,700Z" fill="#8c3490"/>
  {[[520,520,46],[640,372,52],[760,300,46],[848,170,50],[930,112,52],[1010,168,46],[1000,282,56],[830,296,46],[1110,330,52],[1240,500,58],[1290,620,62],[480,640,56],[680,610,50],[862,500,66],[1050,510,54],[765,500,50],[1140,470,48],[1020,640,60]].map(([a,b,r],i)=><g key={i}><circle cx={a} cy={b} r={r} fill="#a8428c"/><circle cx={a-4} cy={b-4} r={r*.7} fill="#bc4e84"/></g>)}
  {C.map(([a,b,r],i)=>{const dx=X-a,dy=440-b,d=Math.hypot(dx,dy)||1;return <BigCoin key={i} id={id+'c'} i={i} t={t} x={a} y={b+2*S(t*1.6+i)-4*lean} r={r} hat={HAT[i]} lean={-9*lean*(i%2?1:.6)} look={[dx/d,dy/d]}/>})}
  <path d="M-200,656H1600V900H-200Z" fill="#1c2c8c"/><path d="M-200,656H1600V668H-200Z" fill="#4c7ce4"/>
  <Shadow x={X} y={Y+3} w={104}/><g transform={`translate(${X},0) scale(${sq.toFixed(3)},1) translate(${-X},0)`}>{slipCap(armed(Officer({id:id+'p',t,who:0,x:X,y:Y,s,f,look}),[84,78],{to:[lp(120,136,up),lp(-352,-336,up)],h:'rest',tu:-10,held:<g transform={`scale(${f*1.2},1.2)`}><Cuffs t={t} a={f*4*S(t*2.4)}/></g>}),slip)}</g>
 </Zoom></Full>};

/* ---------------------------------------------------------------- tw_hotel */
const Case=()=><g><path d="M-20,4V-4Q-20,-14 0,-14Q20,-14 20,-4V4" {...RD} stroke="#5c1c9c" strokeWidth={10}/><path d={bx(-56,2,112,82,18)} fill="#ffc824"/><path d={bx(22,6,32,76,12)} fill="#f08c1c"/><path d="M-30,6V80M20,6V80" {...RD} stroke="#e0389c" strokeWidth={10}/></g>;
const Palm=({x,y,s=1,t=0}:any)=><g transform={`translate(${x},${y}) scale(${s})`}><path d="M-46,-80H46L32,0H-32Z" fill="#ff8c3c"/><path d="M14,-80H46L32,0H8Z" fill="#e0602c"/><path d="M0,-80Q10,-190 0,-280" {...RD} stroke="#14846c" strokeWidth={20}/><g transform={`translate(0,-280) rotate(${f1(2*S(t*1.3))})`}>{[[-150,30,'#1ca878'],[-120,-80,'#30c48c'],[0,-140,'#1ca878'],[120,-84,'#30c48c'],[150,26,'#1ca878']].map(([a,b,c]:any,i)=><path key={i} d={`M0,0Q${a*.35-b*.1},${b-60} ${a},${b}Q${a*.55},${b*.35} 0,18Z`} fill={c}/>)}</g></g>;
const hotel=({l,t,id}:any)=>{const [c0=.35,c1=2.97,c2=3.97,c3=5.43,c4=7.55]=l?.cues||[],cut=c2-.2;
 if(t<cut){const s=1,D=520,a=c0,b=c1-.35,k=cl((t-a)/(b-a)),d=D*(k*.7+.3*ez(k)),g=t<a?0:1-go(t,b-.35,.35),x=120+d,
   z=ez((t-c1+.2)/(cut-c1+.2)),at=[lp(640,895,ez(z*2)),lp(360,492,ez(z*2)),lp(1,4.3,z*z)],light=ez((t-c1-.3)/(cut-c1-.35));
  return <Full><Field id={id+'a'} c={['#241470','#3c2498','#7c3cb4']}/><Zoom at={at}>
   <Disc x={190} y={150} r={52} c="#ffe4a0" h="#c48cff" o={.2}/><g opacity={.7}><TownMass y={620} c="#3a2090" lit="#3a2090"/></g>
   <path d="M-400,640H1700V1000H-400Z" fill="#3a1c84"/><path d="M-400,640H1700V654H-400Z" fill="#8c5cdc"/>
   {/* the hotel */}<path d="M560,650V170Q560,90 640,90H1150Q1230,90 1230,170V650Z" fill="#ff7868"/><path d="M1160,96Q1230,108 1230,170V650H1150V170Q1184,126 1160,96Z" fill="#e04c74"/><path d={bx(536,66,718,48,24)} fill="#ffa488"/>
   {[610,1090].map(a=><g key={a}><path d={`M${a},340V260a38,38 0 0 1 76,0V340Z`} fill="#ffd87c"/><path d={`M${a},560V480a38,38 0 0 1 76,0V560Z`} fill="#ffd87c"/></g>)}
   <path d={bx(728,130,334,112,34)} fill="#4c1c8c"/><Say x={895} y={214} s={82} c="#fff0a8">HOTEL</Say>
   <path d="M780,648V430Q780,330 895,330Q1010,330 1010,430V648Z" fill="#8c2c74"/><path d="M800,648V434Q800,350 895,350Q990,350 990,434V648Z" fill="#ffe08c"/><path d="M895,350V648" {...RD} stroke="#ffb44c" strokeWidth={12}/><circle cx={872} cy={508} r={9} fill="#c43c6c"/><circle cx={918} cy={508} r={9} fill="#c43c6c"/>
   <path d="M740,316Q750,262 800,258H990Q1040,262 1050,316Z" fill="#2cd4c8"/><path d={`M740,314H1050V330${N(5).map(i=>`q-31,44 -62,0`).join('')}Z`} fill="#14a8b4"/>
   <path d="M790,648L720,720H1070L1000,648Z" fill="#ffc88c" opacity={.45}/>
   <Shadow x={x+4} y={664} w={92}/>{armed(Andrea({id:id+'g',t,x,y:662,s,walk:d/(s*STRIDE.andrea),go:g,look:[.8,-.2],mood:'happy'}),[54,50],undefined,{to:[-90,-128],side:1,h:'fist',tu:0,held:<Case/>})}
  </Zoom>{light>0&&<rect x={-20} y={-20} width={1320} height={760} fill="#ffeeb4" opacity={light.toFixed(3)}/>}</Full>}
 // the lobby
 const u=t-cut,point=go(t,c3-.08,.35),lookUp=go(t,c3+.45,.3),shrug=go(t,c3+1.0,.35)*(1-go(t,c4+.9,.4)),wave=go(t,c2-.05,.3)*(1-go(t,c3-.3,.3)),show=go(t,c4-.05,.4),push=ez((t-c4+.25)/1.0),
  at=[640,lp(360,354,push),lp(1,1.07,push)],coin=go(t,c4+.35,.3),shutEye=go(t,c4+1.05,.1),jump=t>c4+.35&&t<c4+.75?S((t-c4-.35)/.4*PI)*26:0,
  CX=910,DY=486,cs=1.22,
  tilt=(tree:any)=>remap(tree,(e:any)=>e.type==='g'&&String(e.props.transform||'').startsWith('translate(6,')?React.cloneElement(e,{transform:e.props.transform+` rotate(${f1(-11*shrug)})`}):undefined),
  clerk=tilt(armed(Clerk({id:id+'k',t,x:0,y:0,s:1,look:lookUp>0?[lp(.8,.9,lookUp),lp(.1,-.9,lookUp)]:[.8,.1]}),[84,80],
   shrug>0?{to:[156,-74-4*S(t*2)],e:[88,-38],up:14,k:shrug,h:'open',tu:-14,m:1}:undefined,
   wave>0?{to:[-156+22*S(t*11),-196],k:wave,h:'open',tu:4+18*S(t*11),side:1}:shrug>0?{to:[-162,-76-4*S(t*2)],e:[-92,-40],up:14,k:shrug,h:'open',tu:14,m:-1}:undefined));
 return <Full><Field id={id+'b'} c={['#8c1464','#c02458','#e84860']}/><Zoom at={at}>
  <path d="M-40,590H1320V760H-40Z" fill="#8c1458"/><path d="M-40,590H1320V602H-40Z" fill="#ff7c80"/>
  {/* the lamp */}<path d="M1166,-60V120" {...RD} stroke="#ffb45c" strokeWidth={10}/><circle cx={1166} cy={172} r={130} fill="#ffd47c" opacity={.2}/><path d="M1096,176C1100,96 1232,96 1236,176Z" fill="#ffc824"/><path d={el(1166,178,44,18)} fill="#fff6c4"/>
  <Palm x={88} y={640} s={.95} t={t}/>
  {/* the golden frame */}<path d={bx(432,30,316,338,46)} fill="#ffc824"/><path d="M748,76V322Q748,368 702,368H470Q548,358 640,340Q712,300 714,200V36Q748,44 748,76Z" fill="#f08c1c"/><path d={bx(458,56,264,286,30)} fill={mix('#6c1c70','#4c2c9c',show)}/>
  {show>0&&<path d={bx(458,56,264,286,30)} fill="#b48cff" opacity={.28*show}/>}
  <path d="M482,340C486,280 530,262 562,254C580,248 586,238 582,226C550,206 538,176 540,146C544,102 564,84 590,84C616,84 636,102 640,146C642,176 630,206 598,226C594,238 600,248 618,254C650,262 694,280 698,340" {...RD} stroke={mix('#b85ca8','#f4e4ff',show)} strokeWidth={lp(9,13,show)}/>
  <g transform={`translate(590,184) scale(${(go(t,c4,.3)*(1+.12*S(cl((t-c4)/.45)*PI))).toFixed(3)})`}><Say x={0} y={26} s={84} c="#fff07c">?</Say></g>
  <path d={bx(478,350,224,62,18)} fill={mix('#d8902c','#ffe070',show)}/><path d={bx(486,357,208,48,13)} fill={mix('#ffc824','#fff4a8',show)}/><Say x={590} y={395} s={40} c="#6c1458">OWNER</Say>
  <g transform={`translate(${CX},${DY}) scale(${-cs},${cs})`}>{clerk}</g>
  {/* the desk */}<path d={bx(640,DY+10,500,200,26)} fill="#5c2cb4"/><path d={bx(1050,DY+14,90,192,24)} fill="#431c8c"/><path d={bx(690,DY+48,320,92,24)} fill="#7440cc"/><path d={bx(618,DY-8,544,32,16)} fill="#ff8c3c"/><path d={bx(618,DY+10,544,14,7)} fill="#e0602c"/>
  {/* the bell that is a coin */}<g transform={`translate(720,${f1(DY-8-jump-12*coin)})`}><path d={el(0,2+jump+12*coin,58,9)} fill="#c4501c" opacity={.6}/>{coin<.5?<g transform={`scale(${(1-coin*.3).toFixed(3)},1)`}><path d={bx(-60,-14,120,16,8)} fill="#f08c1c"/><path d="M-50,-12C-48,-82 48,-82 50,-12Z" fill="#ffc824"/><path d="M14,-64C40,-54 50,-36 50,-12H24C32,-34 28,-52 14,-64Z" fill="#f08c1c"/><circle cx={0} cy={-70} r={11} fill="#ffec7c"/></g>:<g data-fg="1"><circle cx={0} cy={-46} r={52} fill="#f08c1c"/><circle cx={-4} cy={-49} r={47} fill="#ffc824"/><circle cx={-4} cy={-49} r={38} {...RD} stroke="#ffec7c" strokeWidth={5}/>{[-20,14].map(a=>shutEye<.5?<g key={a}><ellipse cx={a} cy={-54} rx={13} ry={16} fill="#fffdf0"/><circle cx={a-6} cy={-52} r={7} fill="#3c1478"/></g>:<path key={a} d={`M${a-13},-54Q${a},-42 ${a+13},-54`} {...RD} stroke="#8c2c1c" strokeWidth={6}/>)}<path d="M-14,-27Q-3,-22 8,-27" {...RD} stroke="#a82c3c" strokeWidth={5}/></g>}</g>
  <Shadow x={250} y={682} w={100} c="#4c0848"/>{armed(Andrea({id:id+'g2',t,x:240,y:680,s:1.08,look:point>0?[.9,lp(0,-.8,point)]:[.9,.1],mood:'kind'}),[54,50],{to:[134,-286],k:point,side:1,h:'point',tu:0})}
  <path d={el(392,682,70,10)} fill="#4c0848" opacity={.45}/><g transform="translate(392,592) scale(1.05)"><Case/></g>
 </Zoom>{u<.4&&<rect x={-20} y={-20} width={1320} height={760} fill="#ffeeb4" opacity={(1-ez(u/.4)).toFixed(3)}/>}</Full>};

/* ---------------------------------------------------------------- tw_title */
const gy=(x:number)=>668-34*S(PI*cl(x/1280));
const Print=({x,k=0,o=1}:any)=><g opacity={o}><path d={el(x,gy(x)+9,27,9)} fill={mix('#8c74e8','#ffe070',k)}/><path d={el(x-30,gy(x)+10,11,7)} fill={mix('#8c74e8','#ffe070',k)}/></g>;
/** the same man in a coat of another colour: the cast's own drawing, only the coat's colours are changed */
const COAT:any={[CAST.coat[0]]:'#8cf4b4',[CAST.coat[1]]:'#20b478',[CAST.coat[2]]:'#0c7864','#24107c':'#085048','#b4a8ff':'#c4fcd8'},NEW=['#8cf4b4','#20b478','#0c7864'],FAR=['#20b478','#14906c','#086054'];
const recoat=(tree:any)=>{let n=0;const go_=(t:any):any=>remap(t,(e:any)=>{const p=e.props||{};if(typeof e.type==='function'&&'late' in p)return <g key="top">{go_((e.type as any)(p))}</g>;if('A' in p)return React.cloneElement(e,{c:n++?NEW:FAR});if(COAT[p.fill]||COAT[p.stroke]){const q=React.Children.toArray(p.children);return React.cloneElement(e,{fill:COAT[p.fill]||p.fill,stroke:COAT[p.stroke]||p.stroke},...(q.length?go_(q):[]))}return undefined});return go_(tree)};
const hatOnly=(tree:any):any=>{const only=(n:any):any=>{if(Array.isArray(n))return n.map(only).filter(Boolean);if(!React.isValidElement(n))return null;if(n.type===BossHat)return n;const p=n.props as any;if(typeof n.type==='function'&&'late' in p){const k=only((n.type as any)(p));return k?<g key="top">{k}</g>:null}if(p.children===undefined)return null;const q=React.Children.toArray(only(React.Children.toArray(p.children)));return q.length?React.cloneElement(n,undefined,...q):null};return only(tree)};
const noHat=(tree:any):any=>remap(tree,(q:any)=>typeof q.type==='function'&&q.props&&'late' in q.props?<g key="top">{undress((q.type as any)(q.props),(n:any)=>n.type===BossHat)}</g>:undefined);
const title=({l,t,id}:any)=>{const [c0=.35,c1=7.84]=l?.cues||[],D=l?.dur||14.3,s=.68,
  X0=20,X1=400,XH=590,
  // he walks, takes the name, pulls the other coat over his own, walks on, is gone
  wEnd=c1*.31,take=go(t,wEnd-.25,.45),grab=go(t,wEnd+.25,.5),lower=go(t,wEnd+.85,.4),don=go(t,c1*.44,.9),wipe=go(t,c1*.44+.65,.55),w2a=c1*.59,w2b=c1*.7,
  k1=cl((t-c0+.25)/(wEnd-c0+.25)),k2=ez((t-w2a)/(w2b-w2a)),bxp=t<w2a?lp(X0,X1,k1*.8+.2*ez(k1)):lp(X1,XH,k2),
  bg=t<w2a?1-go(t,wEnd-.4,.4):go(t,w2a,.25)*(1-go(t,w2b-.3,.3)),arm=take*(1-lower),
  gone=ez((t-c1*.68)/(c1*.13)),bo=1-gone,
  boss=(extra:any)=>Boss({id:id+extra,t,x:bxp,y:gy(bxp),s,walk:(bxp-X0)/(s*STRIDE.boss),go:bg,look:t>c1*.44&&t<c1*.58?[.3,.5]:[.9,.1],arms:['down','reach',arm],cold:1}),
  // the hat stays solid, then sinks to the hill
  tf=c1*.8,fall=ez((t-tf)/(c1*.11)),hx=XH+4*s+34*S(fall*PI*2.5)*(1-fall),hy=lp(gy(XH)-515*s,gy(XH+4)-14,fall),
  // the name: hangs on its cord, into the glove, onto the chest
  hand=[X1+212*s,gy(X1)-318*s],nx=lp(lp(X1+212*s,hand[0],grab),bxp+22*s,lower),ny=lp(lp(gy(X1)-520*s,hand[1]-6,grab),gy(bxp)-262*s,lower),
  // the other coat: waits on its hanger, swings over to him
  coatX=lp(800,X1+4,don),coatY=lp(gy(800)-500*s,gy(X1)-462*s,don)-70*S(PI*don),
  // the coin
  cs=.72,CX0=-90,CH=XH-138,r1=cl((t-c1)/1.3),x1=lp(CX0,CH,r1*.75+.25*ez(r1)),bend=go(t,c1+1.32,.28)*(1-go(t,c1+1.75,.3)),put=go(t,c1+1.75,.38),out=cl((t-c1-2.15)/2.1),x2=lp(CH,1420,out*out*.3+out*.7),
  cx=t<c1+2.15?x1:x2,cw=(cx-CX0)/(cs*STRIDE.coin),cg=t<c1+2.15?1-go(t,c1+1.05,.25):go(t,c1+2.15,.25),cy=gy(cx),
  grabbed=t>c1+1.6,onHead=put>=1,
  reach=go(t,c1+1.3,.28),
  // where the carried hat is, in the coin's own numbers
  rest=(()=>{const a=-34*D2,px=(XH+4*s-CH)/cs,py=(gy(XH+4)-14-gy(CH))/cs;return [px*Math.cos(a)-py*Math.sin(a),px*Math.sin(a)+py*Math.cos(a)]})(),
  lift=ez((t-c1-1.62)/.5),hc=[lp(lp(rest[0],300,lift),lp(300,-4,lift),lift),lp(lp(rest[1],-340,lift),lp(-340,-326,lift),lift)],
  hd=[hc[0]+26-92,hc[1]+210],hl=Math.min(1,108/(Math.hypot(hd[0],hd[1])||1)),ha=[92+hd[0]*hl,-210+hd[1]*hl],
  coinTree=armed(CoinMan({id:id+'c',t,walk:cw,go:cg,look:t<c1+1.3?[.8,.5]:t<c1+2.1?[.6,.8-1.2*put]:[.9,0],tag:0}),[52,48],t<c1+2.45?{to:ha,k:reach*(1-go(t,c1+2.13,.3)),side:1,h:'rest'}:undefined),
  coinDraw=onHead?coinTree:remap(coinTree,(e:any)=>e.type===BossHat?<g key="nohat"/>:undefined),
  prints=N(9).map(i=>X0+20+i*s*STRIDE.boss/2).filter(x=>x<XH),ti=Math.min(c1+1.55,D-2.6);
 return <Full><Field id={id+'f'} c={['#140c5c','#2a1884','#4c2ca4']}/><Zoom at={[640,360,1]}>
  <Disc x={680} y={356} r={268} c="#ffe8b0" h="#c49cff" o={.13}/><path d={el(590,290,52,44)+el(775,420,70,58)+el(720,215,28,24)} fill="#f8d494"/>
  <path d={`M-60,${gy(0)}C300,${gy(0)-45} 980,${gy(0)-45} 1340,${gy(0)}V760H-60Z`} fill="#3a2094"/><path d={`M-60,${gy(0)}C300,${gy(0)-45} 980,${gy(0)-45} 1340,${gy(0)}`} {...RD} stroke="#8c6ce4" strokeWidth={9}/>
  {prints.map((x,i)=>x<bxp-30&&<Print key={i} x={x} k={t>c1&&cx>x-20?1:0}/>)}
  {/* the cords the name and the coat hang on */}<g opacity={1-go(t,c1*.62,.5)}><path d={`M${f1(X1+212*s)},-20V${f1(lp(gy(X1)-520*s,-40,go(t,wEnd+.5,.4)))}`} {...RD} stroke="#a47cf4" strokeWidth={6}/><path d={`M800,-20V${f1(lp(gy(800)-500*s,-40,go(t,c1*.44+.2,.5)))}`} {...RD} stroke="#a47cf4" strokeWidth={6}/></g>
  {gone<1&&<g opacity={bo.toFixed(3)}><Shadow x={bxp} y={gy(bxp)+6} w={104}/>{wipe<1&&noHat(boss('b'))}{wipe>=1&&recoat(noHat(boss('g')))}{wipe>0&&wipe<1&&<><clipPath id={id+'w'}><rect x={bxp-320} y={0} width={640} height={f1(lp(gy(bxp)-440*s,gy(bxp)-40,wipe))}/></clipPath><g clipPath={`url(#${id}w)`}>{recoat(noHat(boss('g')))}</g></>}</g>}
  {don<1||wipe<1?<g transform={`translate(${f1(coatX)},${f1(coatY)}) rotate(${f1(3*S(t*1.7)*(1-don)-14*S(PI*don))}) scale(${s*.85})`} opacity={(1-go(t,c1*.44+.9,.3)).toFixed(3)}>{recoat(BossCoatArt({id:id+'ct',t,hanger:don<.1?1:0}))}</g>:null}
  {gone<1&&<g opacity={bo.toFixed(3)}><NameTag x={nx} y={ny} w={lp(150,76,ez(lower))} loop={0} swing={6*S(t*2.1)*(1-grab)}/></g>}
  {t<tf?hatOnly(boss('h')):t<c1+1.6&&<g transform={`translate(${f1(hx)},${f1(hy)}) rotate(${f1(18*S(fall*PI*3)*(1-fall))})`}><BossHat s={s}/></g>}
  {t>c1-.1&&<><Shadow x={cx} y={cy+6} w={84}/><g transform={`translate(${f1(cx)},${f1(cy)}) rotate(${f1(34*bend)}) scale(${cs})`}>{coinDraw}{grabbed&&!onHead&&<g transform={`translate(${f1(hc[0])},${f1(hc[1])}) rotate(${f1(lp(-34,-7,lift))})`}><BossHat s={lp(s/cs,.92,lift)}/></g>}</g></>}
  {t>=ti&&<g transform="translate(640,14) scale(.62) translate(-640,0)"><TitleTags u={(t-ti)*1.4} t={Math.min(t,ti+1.2)} y={20}/></g>}
 </Zoom></Full>};
export const andrea40:any={tw_easy:easy,tw_hotel:hotel,tw_title:title};
export const andrea40Colors:any={tw_easy:'#f0445c',tw_hotel:'#f0445c',tw_title:'#f0445c'};
