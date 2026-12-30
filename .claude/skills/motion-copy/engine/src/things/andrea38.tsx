import React from 'react';
import {Full,go,mix,Say} from './kit';
import {Boss,Officer,Pico,NameTag,BossHat,CAST,STRIDE,placeOf} from './andreacast';
import {SeatBoss,Soul,TrainChair} from './andrea14';
import {Field,Disc} from './calm';
import {Candle} from './andrea36';
/** THE BORROWED NAME, part 38, first two minutes in the order of the audio, calm places: tw_unname, tw_doors, tw_silent.
 * tw_unname cues = [start, "Well", "His real name", "boss"]; ten candles at "ten people": the tag is turned over; the man without the name and his shadow.
 * tw_doors  cues = [start, "street", "door", "And in the end", "waiting room"]: he slips from door to door, the knocking, the last door.
 * tw_silent cues = [start, "But", "Eight months later", "secrets"]: he says nothing; the empty chair, the shut box. */
const S=Math.sin,PI=Math.PI,N=(n:number)=>Array.from({length:Math.max(0,n)},(_,i)=>i),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,ez=(k:number)=>{k=cl(k);return k*k*(3-2*k)},f1=(v:number)=>String(Math.round(v*10)/10),RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const};
const el=(x:number,y:number,a:number,b=a)=>`M${f1(x-a)},${f1(y)}a${f1(a)},${f1(b)} 0 1 1 ${f1(2*a)},0a${f1(a)},${f1(b)} 0 1 1 ${f1(-2*a)},0Z`,bx=(x:number,y:number,w:number,h:number,r=8)=>`M${f1(x+r)},${f1(y)}h${f1(w-2*r)}q${r},0 ${r},${r}v${f1(h-2*r)}q0,${r} ${-r},${r}h${f1(-(w-2*r))}q${-r},0 ${-r},${-r}v${f1(-(h-2*r))}q0,${-r} ${r},${-r}Z`;
const Zoom=({x=640,y=360,k=1,children}:any)=><g transform={`translate(${x},${y}) scale(${k.toFixed(4)}) translate(${-x},${-y})`}>{children}</g>;

/* ---------------------------------------------------------------- tw_unname */
/** a police glove from the right, 0,0 = the pinch; back = fingers behind the card, else the thumb in front */
const Pinch=({back}:any)=>{const g=CAST.white,n=CAST.teal;return back?<g><path d="M20,-40C60,-86 130,-92 190,-70V60H40Z" fill={g[2]}/><path d={bx(-22,-62,150,52,26)} fill={g[2]}/></g>:<g>
 <path d="M150,-84L900,-150V210L150,82Z" fill={n[1]}/><path d="M150,20L900,80V210L150,82Z" fill={n[2]}/><path d={bx(140,-92,52,182,20)} fill={CAST.sun[1]}/>
 <path d="M42,-58C90,-84 150,-82 162,-66V68C130,88 70,84 40,60Z" fill={g[1]}/><path d="M42,40C80,60 130,64 162,44V68C130,88 70,84 40,60Z" fill={g[2]}/>
 <g transform="rotate(12 90 24)"><path d={bx(-42,0,180,54,27)} fill={g[1]}/><path d="M-18,54H112Q132,54 137,36Q70,48 -38,38Q-32,54 -18,54Z" fill={g[2]}/><path d={bx(-30,12,30,22,11)} fill={g[0]}/></g>
 {[0,1,2].map(i=><g key={i}><path d={bx(62-i*4,-66+i*30,96,32,16)} fill={g[1]}/><path d={bx(72-i*4,-44+i*30,80,8,4)} fill={g[2]}/></g>)}</g>};
const unname=({l,t,id}:any)=>{const [,c1=3.65,c2=7.48,c3=11.85]=l?.cues||[],q=c2-.1,c=CAST.coat;
 if(t<q){const a=ez(t/(c1*.5)),hin=go(t,c1,.55),p=cl((t-c1-.75)/.9),k=Math.max(.012,Math.abs(Math.cos(PI*ez(p)))),backside=ez(p)>.5,
   swing=2.4*S(t*1.9)*(1-go(t,c1+.2,.5)),CX=600,CY=430,Y=CY-358.4,hx=lp(1520,CX+258*k,hin),hy=CY+40-18*S(PI*ez(p)),br=3*S(t*1.7),wink=S(PI*cl((t-c1*.45)/.9)),qs=1+.07*S(PI*cl((t-c1-2.5)/.7));
  return <Full><Field id={id} c={['#24107c','#3c1c98','#4c24a4']}/><Disc x={1080} y={120} r={120} c="#8c5cf0" h="#c0a4fc" o={.14}/><Zoom x={600} y={400} k={1+.06*a}>
   <g transform={`translate(0,${f1(br)})`}>
    <path d="M360,-40C250,20 130,60 90,190C40,360 40,560 0,800H1220C1180,560 1180,360 1130,190C1090,60 960,20 850,-40Z" fill={c[1]}/><path d="M850,-40C960,20 1090,60 1130,190C1180,360 1180,560 1220,800H960C1010,540 1000,240 850,-40Z" fill={c[2]}/>
    <path d="M360,-40H850L600,150Z" fill={c[2]}/><path d="M470,-40H740L600,120Z" fill={CAST.lining}/>
    <path d="M370,-60L600,100L520,190L380,150L420,230C340,190 250,110 235,40Z" fill={c[0]}/><path d="M840,-60L600,100L690,190L830,150L790,230C870,190 960,110 975,40Z" fill={c[0]}/><path d="M600,100L690,190L830,150L790,230C720,235 650,190 600,100Z" fill={mix(c[0],c[1],.6)}/>
    <path d="M140,300C130,450 120,600 100,760" {...RD} stroke={c[0]} strokeWidth={30}/>{[0,1].map(i=><g key={i}><path d={el(930,330+i*220,40)} fill={CAST.sun[2]}/><path d={el(924,324+i*220,34)} fill={CAST.sun[1]}/></g>)}
    <g transform={`translate(${CX},${f1(Y)}) rotate(${f1(swing)})`}>
     <path d="M-9,234C-147,147 -96,4 0,0C96,4 147,147 9,234" {...RD} stroke="#c46cfc" strokeWidth={15}/></g></g>
   {hin>0&&<g transform={`translate(${f1(hx)},${f1(hy+br)})`}><Pinch back={1}/></g>}
   <g transform={`translate(${CX},${f1(br)}) scale(${k.toFixed(3)},1) translate(${-CX},0) rotate(${f1(swing)} ${CX} ${f1(Y)})`}>
    {!backside?<NameTag x={CX} y={CY} w={520} loop={0}/>:<><path d={bx(-242+CX,CY-145,520,342,56)} fill="#5a24b4" opacity={.55}/><path d={bx(CX-260,CY-171,520,342,56)} fill="#fff2d4"/><path d={`M${CX-260},${CY+115}Q${CX-260},${CY+171} ${CX-204},${CY+171}H${CX+204}Q${CX+260},${CY+171} ${CX+260},${CY+115}C${CX+160},${CY+145} ${CX-160},${CY+145} ${CX-260},${CY+115}Z`} fill="#ffd0a4"/><path d={bx(CX-48,CY-141,96,38,19)} fill="#5a1c94"/><g transform={`translate(${CX},${CY+30}) scale(${qs.toFixed(3)})`}><Say x={0} y={90} s={260} c="#d8286c">?</Say></g></>}
    {!backside&&wink>0&&<path d={`M${f1(lp(CX-250,CX+170,cl((t-1.7)/.9)))},${CY-168}h56l-70,336h-56Z`} fill="#ffffff" opacity={.4*wink}/>}</g>
   {hin>0&&<g transform={`translate(${f1(hx)},${f1(hy+br)})`}><Pinch/></g>}
  </Zoom></Full>}
 /* the man without the name, and what stands behind him */
 const u=t-q,up=go(t,q+.05,c3-q-.1),grow=go(t,c3-.1,.7),eyes=go(t,c3,.35),hands=go(t,c3+.65,.7),out=(i:number)=>go(t,c3+1.45+i*.15,.2),
  sy=lp(470,34,up)-12*grow+4*S(t*1.2),ss=lp(.8,1,up)*(1+.05*grow),plate=go(t,c2+.7,.4),lk:number[]=t<c3+.35?[.15*S(t*1.1),0]:t<c3+2.6?[0,-.15]:[.1*S(t),.35];
 const WIN=[[60,488],[180,520],[300,474],[410,536],[872,536],[990,478],[1110,520],[1220,486]];
 return <Full><Field id={id} c={['#6c0c3c','#a41444','#d02c4c']}/><Zoom x={640} y={420} k={1+.035*ez(u/6)}>
  <Disc x={640} y={300} r={330} c="#dc3c50" h="#ff7c5c" o={.12}/>
  <g transform={`translate(640,${f1(sy+330)}) scale(${ss.toFixed(3)}) translate(-640,-330)`} opacity={go(t,q,.3)}>
   <path d="M150,720C170,420 330,330 500,300L640,380L780,300C950,330 1110,420 1130,720Z" fill="#30085c"/>
   <path d="M500,130H780V250Q780,350 640,370Q500,350 500,250Z" fill="#240450"/>
   <path d="M360,140C390,190 540,205 640,205C740,205 880,188 920,132C820,90 460,90 360,140Z" fill="#30085c"/><path d="M490,128C480,40 500,-22 556,-24C590,-26 612,-4 640,-6C672,-8 696,-30 730,-20C790,-4 800,60 790,128C720,152 560,152 490,128Z" fill="#30085c"/>
   <path d="M500,300L420,214Q450,330 590,372ZM780,300L860,214Q830,330 690,372Z" fill="#3c1070"/>
   {eyes>0&&[-64,64].map(d=><g key={d}><path d={el(640+d,252,58,44*eyes)} fill="#fff6a4" opacity={.18}/><path d={el(640+d,252,38,23*eyes)} fill="#fff6a4"/></g>)}</g>
  <path d="M-60,800V452H116V420H238V470H360V430H468V500H560V540H720V500H816V430H940V462H1052V424H1168V456H1340V800Z" fill="#5c0c4c"/><path d="M-60,566H1340V800H-60Z" fill="#40083c"/>
  {WIN.map(([a,b],i)=><path key={i} d={`M${a-19},${b+28}V${b-6}a19,19 0 0 1 38,0V${b+28}Z`} fill={mix('#ffc84c','#3c0838',out([0,6,2,5,3,7,1,4][i]))}/>)}
  {hands>0&&[[232,424,1],[1052,428,-1]].map(([x,y,f],i)=><g key={i} transform={`translate(${x},${f1(lp(y-120,y,hands))}) scale(${f},1)`} opacity={cl(hands*3)}><path d="M-200,-30C-150,-90 -60,-96 -20,-44L-40,6Z" fill="#30085c"/><path d="M-70,0Q-70,-58 -6,-64Q70,-68 104,-34Q118,-14 110,0Z" fill={CAST.glove[1]}/>{[[-42,56,-6],[0,72,-2],[42,66,3],[82,46,9]].map(([a,h,r],j)=><g key={j} transform={`translate(${a},-16) rotate(${r})`}><path d={bx(-19,-8,38,h,19)} fill={CAST.glove[1]}/><path d={bx(6,0,13,h-12,6)} fill={CAST.glove[2]}/></g>)}</g>)}
  <path d="M596,330L490,604H790L684,330Z" fill="#ffc48c" opacity={.16}/><path d={el(640,606,200,32)} fill="#ffc47c" opacity={.75}/><path d={el(646,606,84,12)} fill="#5c0c4c" opacity={.6}/>
  {N(10).map(i=>{const k=go(t,c3+2.6+i*.09,.3);return k>0&&<g key={i} opacity={k}><Candle x={(i<5?160:780)+(i%5)*85} y={626} s={.55} t={t} k={k}/></g>})}<Boss id={id+'b'} t={t} x={640} y={606} s={.56} look={lk} lid={.08} cold={1}/></Zoom>
  <g opacity={plate} transform={`translate(0,${f1(16*(1-plate))})`}><path d={bx(318,634,644,66,33)} fill="#fff2dc"/><Say x={640} y={680} s={38} c="#8c1450">MATTEO MESSINA DENARO</Say></g></Full>};

/* ---------------------------------------------------------------- tw_doors */
const DOOR=[['#ff7868','#e0486c','#ffa488'],['#30d0c8','#1490b4','#8cf4dc'],['#ff78bc','#cc3ca8','#ffc4e4'],['#ffd02c','#ff9430','#fff07c']];
const Leaf=({x,w,h,y,c}:any)=>w<2?null:<g><path d={bx(x,y-h,w,h,14)} fill={c[0]}/><path d={bx(x+w*.72,y-h,w*.28,h,14)} fill={c[1]}/><path d={bx(x+w*.14,y-h*.86,w*.46,h*.32,18)+bx(x+w*.14,y-h*.42,w*.46,h*.3,18)} fill={c[1]} opacity={.55}/><path d={el(x+w*.14,y-h*.48,Math.min(14,w*.08),14)} fill="#fff6d0"/></g>;
/** the officer's list: 0,0 = its lower left part, in the hand; x = how many crosses */
const List=({k=3,m=1}:any)=><g><path d={bx(-22,-112,110,140,12)} fill="#e8e0ff"/><path d={bx(-30,-120,110,140,12)} fill="#fff6e4"/><path d={bx(0,-132,50,24,9)} fill="#ffb02c"/>{[0,1,2].map(i=><g key={i}><path d={bx(-16,-92+i*36,44,12,6)} fill="#8c70d0"/>{[0,1].map(j=>{const q=cl((k-i)*2-j);return q>0&&<path key={j} d={j?`M62,${-100+i*36}l${f1(-26*q)},${f1(26*q)}`:`M36,${-100+i*36}l${f1(26*q)},${f1(26*q)}`} {...RD} stroke="#e0245c" strokeWidth={10}/>})}</g>)}</g>;
const PlateYear=({y}:any)=><g transform="translate(1112,88)"><path d={bx(-118,-52,236,104,24)} fill="#fff4dc"/><Say x={0} y={24} s={68} c="#d8285c">{String(y)}</Say></g>;
/** the end of his coat, caught at a door's edge: 0,0 = at the edge near the floor */
const Tail=({t,k}:any)=>k<=.01?null:<g transform={`scale(${f1(k)},1)`}><path d={`M8,-150C-20,-110 -50,-60 ${f1(-96+5*S(t*7))},-26Q-60,-6 -40,-22Q-20,0 8,-10Z`} fill={CAST.coat[1]}/><path d={`M8,-70C-14,-50 -34,-30 -40,-22Q-20,0 8,-10Z`} fill={CAST.coat[2]}/><path d={`M${f1(-96+5*S(t*7))},-26Q-60,-6 -40,-22L-46,-30Q-62,-18 ${f1(-86+5*S(t*7))},-34Z`} fill={CAST.lining}/></g>;
const doors=({l,t,id}:any)=>{const [,c1=5.8,c2=7.2,c3=8.28,c4=10.28]=l?.cues||[],q=c3-.1;
 if(t<q){const s=.72,ST=STRIDE.off0*s,X=(i:number)=>560+290*i,stop=(i:number)=>X(i)-200,x0=stop(3)-880,
   seg=[[.15,c1-.15,x0,stop(3)],[c1+.4,c2-.1,stop(3),stop(4)]];
  let x=x0,g=0;for(const [a,b,p,z] of seg){if(t>=a){const k=cl((t-a)/(b-a));x=lp(p,z,lp(k,ez(k),.25));g=k<1?cl(Math.min(k*(b-a),(1-k)*(b-a))*4):0}}
  const walk=(x-x0)/ST,K=[[c1-.1,c1+.3],[c2-.1,c2+.2]];
  let arm=0,knock=0;K.forEach(([a,b])=>{if(t>=a-.12&&t<b+.2){arm=go(t,a-.12,.18)*(1-go(t,b,.2));knock=t>a&&t<b?Math.max(0,S((t-a)/(b-a)*PI*4)):0}});
  const list=go(t,c2+.2,.25),arms:any=['down','stop',Math.max(arm,list)],cam=x-370,
   /* how far each door stands open; he hides behind the first three, then the officer knocks */
   op=(i:number)=>i===1?.6*(1-go(t,c1*.2,.45)):i===2?.6*go(t,c1*.34,.4)*(1-go(t,c1*.58,.35)):i===3?.6*go(t,c1*.66,.35)*(1-go(t,c1*.84,.35))+go(t,c1+.25,.3):i===4?go(t,c2+.15,.3):0,
   year=Math.floor(lp(1993,2023.99,cl((t-.35)/(q-1))));
  return <Full><Field id={id} c={['#10186c','#1c2c94','#2c44ac']}/><Disc x={430} y={96} r={58} c="#fff4c0" h="#8cd4ff" o={.2}/>
   <g transform={`translate(${f1(-cam)},0)`}>
    <path d={`M-600,170H3200V650H-600Z`} fill="#24208c"/><path d="M-600,156H3200V186H-600Z" fill="#3c34ac"/><path d="M-600,640H3200V760H-600Z" fill="#141460"/><path d="M-600,640H3200V654H-600Z" fill="#5c6cd8"/>
    {[0,1,2,3,4,5,6].map(i=>{const o=op(i),W=200,L=X(i)-W/2,H=432,gap=W*.68*o,cid=id+'d'+i,col=DOOR[[0,1,2,0,1,3,2][i]],sh=S((t-c1-.5)*11)*go(t,c1+.5,.15)*(1-go(t,c1+1.3,.2));return <g key={i}><path d={bx(L-18,640-H-20,W+36,H+20,26)} fill="#4c44c4"/>
     <path d={bx(L,640-H,W,H,14)} fill={i===3&&t>c1?'#ffb45c':'#0c0838'}/><clipPath id={cid}><rect x={L} y={640-H} width={W} height={H}/></clipPath>
     <g clipPath={`url(#${cid})`}>{i===3&&t>c1&&o>0&&<g transform={`translate(${f1(L+70+9*sh)},0)`}><Soul id={id+'gr'} t={t} who={0} x={0} y={652} s={1} f={-1} look={[.3+.9*sh,0]} mouth="o"/>{[[-30,-4],[4,-18],[38,-6]].map(([a,b],j)=><g key={j} transform={`translate(${f1(a-8+4*sh)},${f1(652-308+b)}) rotate(${a/2})`}><path d={bx(-19,-12,38,24,12)} fill="#ff5cac"/><path d="M-6,-12V12M6,-12V12" {...RD} stroke="#cc2c98" strokeWidth={4}/></g>)}</g>}</g>
     <Leaf x={L+gap} w={W-gap} h={H} y={640} c={col}/>
     {i===1&&<g transform={`translate(${f1(L+gap+4)},628)`}><Tail t={t} k={1-go(t,c1*.2+.75,.25)}/></g>}
     {i===3&&t<c1&&<g transform={`translate(${f1(L+gap+4)},628)`}><Tail t={t} k={go(t,c1*.7,.3)*(1-go(t,c1*.84+.2,.25))}/></g>}
     {i===2&&(()=>{const k=go(t,c1*.37,.35)*(1-go(t,c1*.57,.3));return k>0&&<g opacity={cl(k*4)}><clipPath id={cid+'h'}><rect x={L-120} y={200} width={120+gap} height={300}/></clipPath><g clipPath={`url(#${cid}h)`}><BossHat x={L+gap+60-78*k} y={f1(372+5*S(t*3))} s={.66} a={-14}/></g></g>})()}</g>})}
    <path d={el(x+4,664,92,13)} fill="#080c48" opacity={.55}/><Officer id={id+'o'} t={t} who={0} x={x+14*knock} y={662} s={s} walk={walk} go={g} arms={arms} look={list>.5?[.7,.5]:[1,0]} held={list>.5&&<g transform="scale(1.25)"><List k={2+go(t,c2+.45,.3)}/></g>}/>
   </g><PlateYear y={year}/></Full>}
 /* the last door */
 const u=t-q,sw=go(t,q+.12,1.0),s=.76,SY=528,drop=cl((t-c4)/.75),hold=go(t,q+.95,.45),turn=(a:number)=>cl((t-a)/.6),
  chair=['#ff9c8c','#ff6470','#d0348c'],hp=placeOf(0,'stop',{x:182,y:712,s:1.02}),fall=drop*drop,arm:any=['stop','down',go(t,c4,.4)];
 const Magz=()=>{const k=Math.max(turn(c3+1.2)<1?turn(c3+1.2):0,turn(c4+1.3)<1?turn(c4+1.3):0);return <g transform="rotate(-6)"><path d={bx(-20,-112,166,136,10)} fill="#8c5cf0"/><path d={bx(-14,-106,77,124,6)+bx(63,-106,77,124,6)} fill="#fff6e4"/><path d={bx(-2,-92,54,44,8)} fill="#4cb8fc"/><path d={bx(74,-92,54,12,6)+bx(74,-68,54,12,6)+bx(74,-44,38,12,6)+bx(-2,-34,54,12,6)} fill="#d8a4cc"/>{k>0&&<path d={`M63,-106Q${f1(63+Math.cos(PI*ez(k))*40)},-134 ${f1(63+77*Math.cos(PI*ez(k)))},${f1(-106-22*S(PI*k))}V${f1(18-22*S(PI*k))}Q${f1(63+Math.cos(PI*ez(k))*40)},-4 63,18Z`} fill="#ffe4f0"/>}<path d="M63,-106V18" {...RD} stroke="#c0a4fc" strokeWidth={5}/></g>};
 return <Full><Field id={id} c={['#084c68','#0a6478','#0c7c80']}/><Zoom x={760} y={420} k={1+.03*ez(u/6)}>
  <path d={bx(336,70,1000,600,40)} fill="#ffcc6c"/><path d={bx(336,70,1000,70,36)} fill="#ffb45c"/><Disc x={830} y={130} r={50} c="#fff6c8" h="#fff6c8" o={.4}/><path d="M336,590H1340V670H336Z" fill="#f08c54"/>
  {[[505,1],[800,0],[1104,2]].map(([x,w],i)=><g key={i}><path d={el(x+10,656,112,13)} fill="#a44c4c" opacity={.45}/><TrainChair x={x} y={SY} c={i===1?['#5cd4d0','#30b4bc','#1c8c9c']:['#b49cff','#7c50f0','#4c28bc']} s={s}/></g>)}
  <Soul id={id+'g'} t={t} who={0} sit={1} x={505} y={SY} s={s} look={t>c4-.6&&t<c4+.9?[-.9,0]:[.4,.4]} mouth="smile" fr={[54,118,'rest',0,1,1]} nr={[-48,122,'rest',0,-1,-1]} lap={['#ffc4e4','#ff78bc','#cc3ca8']}/>
  <SeatBoss id={id+'B'} t={t} x={800} y={SY} s={s} look={t<c4+.5?[.85,.25]:[-.9,0]} lid={.12} arms={['down','reach',hold]}/>
  {hold>.55&&(()=>{const h=placeOf('boss','reach',{x:0,y:186,s:1,side:'far'});return <g transform={`translate(800,${SY}) scale(${s})`}><g transform={`translate(${f1(h[0]-20)},${f1(h[1]+6)})`}><Magz/></g></g>})()}
  <Soul id={id+'m'} t={t} who={3} sit={1} x={1104} y={SY} s={s} f={-1} look={[.5+.3*S(t*.9),.2]} mouth="smile" fr={[70,112,'rest',0,1,1]} nr={[-30,120,'rest',0,-1,-1]} lap={['#a4f05c','#30c46c','#0c8c8c']}/>
  {[505,800,1104].map((x,i)=><TrainChair key={i} x={x} y={SY} c={i===1?['#5cd4d0','#30b4bc','#1c8c9c']:['#b49cff','#7c50f0','#4c28bc']} s={s} front={1}/>)}
  <Leaf x={lp(336,1268,sw)} w={1000-932*sw} h={600} y={670} c={DOOR[3]}/>
  <path d="M-60,670H1340V760H-60Z" fill="#083c58"/><path d={`M336,670L${f1(336+944*sw)},670L${f1(200+700*sw)},760H40Z`} fill="#ffd47c" opacity={.55*sw}/>
  <path d="M300,44H1340V74H336V670H300Z" fill="#30b4bc"/>
  <path d={el(190,714,130,17)} fill="#04283c" opacity={.6}/><Officer id={id+'o'} t={t} who={0} x={182} y={712} s={1.02} arms={arm} look={t<c4+.5?[1,0]:[.6,.7]} held={t<c4&&<List/>}/>
  {t>=c4&&<g transform={`translate(${f1(hp[0]+6*S(drop*PI*.5))},${f1(lp(hp[1],620,fall))}) rotate(${f1(78*ez(drop))}) scale(1,${f1(lp(1,.75,ez((drop-.7)/.3)))})`}><List/></g>}
 </Zoom></Full>};

/* ---------------------------------------------------------------- tw_silent */
const BX=360,TY=528,SEAT=['#ff9c8c','#ff6470','#d0348c'];
const Room=({id,t,c,lampc,children}:any)=><><Field id={id} c={c}/><path d="M-40,646H1320V760H-40Z" fill="#000050" opacity={.28}/>
 <g transform={`rotate(${f1(.5*S(t*.8))} 640 -40)`}><path d="M640,-40V70" {...RD} stroke="#ffd45c" strokeWidth={12}/><path d="M590,142L230,660H1050L690,142Z" fill={lampc} opacity={.13}/><path d="M552,142C556,84 596,58 640,58C684,58 724,84 728,142Z" fill="#ff8a1e"/><path d="M660,62C698,74 726,100 728,142H678C684,108 678,80 660,62Z" fill="#e8483c"/><path d={el(640,144,62,17)} fill="#fff6a4"/></g>{children}</>;
const Table=()=><g><path d={el(660,672,540,20)} fill="#04204c" opacity={.45}/><path d="M236,570L222,668M1072,570L1086,668" {...RD} stroke="#c04c38" strokeWidth={38}/><path d={bx(176,TY,956,40,18)} fill="#ffa04c"/><path d={bx(196,TY+34,916,54,16)} fill="#e86c3c"/></g>;
const silent=({l,t,id}:any)=>{const [,c1=3.92,c2=5.67,c3=9.07]=l?.cues||[],q=c2-.1;
 if(t<q){const bub=go(t,.35,.55),zip=cl((t-c1)/.55),shut=go(t,c1+.6,.45),away=go(t,c1+.15,.4),sink=go(t,c1+.55,.8),k=bub*(1-shut),lean=go(t,.2,1)*(1-.7*sink);
  const hp=placeOf('boss','card',{x:BX,y:656+186,s:1,side:'near'}),boss=(n:string)=><SeatBoss id={id+n} t={t} x={BX} y={656} s={1} tag={0} look={[lp(.8,-1,away),lp(0,.25,away)]} lid={.14+.2*away} arms={['down','card',1]}/>;
  return <Full><Room id={id} t={t} c={['#06584c','#0a7460','#0c807c']} lampc="#fff4a4"><Zoom x={640} y={420} k={1+.035*ez(t/(c1*.65))}>
   <TrainChair x={BX-30} y={600} c={SEAT} s={.98}/>
   {boss('B')}
   <g transform={`rotate(${f1(-6*lean)} 1010 760)`}><Officer id={id+'o'} t={t} who={1} x={1000} y={750+16*sink} s={.98} f={-1} arms={['point','down',.47*sink]} look={[.9,lp(.1,.9,sink)]} held={<g transform={`rotate(${f1(lp(8,70,sink)+(t>1&&t<c1?4*S(t*7):0))})`}><path d="M-8,-58H8V26H-8Z" fill="#ffd02c"/><path d="M-8,26H8L0,46Z" fill="#ffe4cc"/><path d="M-3,39H3L0,46Z" fill="#3c1280"/><path d={bx(-8,-74,16,18,6)} fill="#ff5c84"/></g>}/>
    {/* her mouth: eager, then disappointed */}<g transform={`translate(1000,${f1(750+16*sink)}) scale(-.98,.98) translate(4,-390) rotate(1.8) scale(1.02,.94)`}><path d={el(34,38,17,9)} fill="#ffa480"/>{sink<.25?<path d={el(34,39,7,5+1.5*S(t*3))} fill="#a42460"/>:<path d="M24,43Q34,32 45,42" {...RD} stroke="#a42460" strokeWidth={5}/>}</g></g>
   <Table/><clipPath id={id+'hd'}><rect x={hp[0]-84} y={hp[1]-44} width={136} height={80} rx={30}/></clipPath><path d={el(hp[0]-8,TY+10,66,8)} fill="#a4442c" opacity={.6}/><g clipPath={`url(#${id}hd)`}>{boss('H')}</g>
   <g transform={`translate(772,${TY})`}><path d="M-96,6L-72,-30H20L10,6Z" fill="#fff6e4"/><path d="M10,6L20,-30H104L112,6Z" fill="#f0e4ff"/><path d="M14,-32L10,8" {...RD} stroke="#8c5cf0" strokeWidth={7}/><path d="M-62,-18H-6M-68,-6H-12M34,-18H82" {...RD} stroke="#c0a4e0" strokeWidth={6}/></g>
   {k>.01&&<g transform={`translate(455,366) scale(${k.toFixed(3)}) translate(-455,-330)`}><path d="M478,296C470,190 530,150 640,150C760,150 820,190 820,262C820,334 760,372 640,372C596,372 562,366 536,354L450,356L494,318C484,310 480,304 478,296Z" fill="#ffffff"/>
    {[0,1,2].map(i=>{const D=c1*(.32+.16*i),a=go(t,D,.3);return a>0&&<path key={i} d={el(575+i*76,262-10*S(PI*cl((t-D)/.5))-7*Math.max(0,S(t*4-i*1.1))*go(t,c1*.8,.3)*(1-zip),22*a)} fill="#5c34c4"/>})}
    {zip>0&&<g><path d={`M822,262H${f1(822-346*zip)}`} {...RD} stroke="#6c48d4" strokeWidth={17}/><path d={N(Math.floor(16*zip)).map(i=>`M${812-i*22},${248+(i%2)*6}v${22}`).join('')} {...RD} stroke="#3c1c9c" strokeWidth={8}/><g transform={`translate(${f1(822-346*zip)},262)`}><path d={bx(-22,-24,40,48,12)} fill="#ffb02c"/><path d={bx(-10,16,16,44,8)} fill="#ff8a1e"/></g></g>}</g>}
  </Zoom></Room></Full>}
 const u=t-q,T=(i:number)=>c2+.1+i*(c3-c2-.9)/8,left=N(8).filter(i=>t>=T(i)).length,snap=ez((t-c3+.08)/.2),bump=S(PI*cl((t-c3-.1)/.3)),kf=cl((t-c3-.4)/Math.max(.6,(l?.dur||10.66)-c3-.7)),lid=lp(-112,0,snap*snap);
 const Page=({n}:any)=><g><path d={bx(-80,0,160,176,16)} fill="#fff6e4"/><path d="M-80,56V16Q-80,0 -64,0H64Q80,0 80,16V56Z" fill={['#ff6470','#7c50f0','#2c9cfc','#ff5cac'][n%4]}/><path d="M-44,28H-10M10,28H44" {...RD} stroke="#fff6e4" strokeWidth={10}/><path d={bx(-48,84,96,16,8)+bx(-48,118,96,16,8)} fill="#c0a4e0"/></g>;
 return <Full><Room id={id} t={t} c={['#24148c','#3c2ca0','#4c44b0']} lampc="#ffd4a4"><Zoom x={640} y={420} k={1.035-.035*ez(u/2.5)}>
  <g transform="translate(940,170)"><path d={bx(-66,14,156,176,16)} fill="#140c5c" opacity={.45}/><Page n={left}/><path d="M-46,-12V14M46,-12V14" {...RD} stroke="#ffd45c" strokeWidth={11}/></g>
  <TrainChair x={BX-30} y={600} c={SEAT} s={.98}/><TrainChair x={BX-30} y={600} c={SEAT} s={.98} front={1}/>
  {N(8).map(i=>{const k=cl((t-T(i))/1.25);if(k<=0||k>=1)return null;const d=i%2?1:-1;return <g key={i} transform={`translate(${f1(940+d*150*S(k*PI*1.2)-60*k*(i%3))},${f1(170+520*k*k+40*k)}) rotate(${f1(d*38*S(k*5))}) scale(1,${f1(Math.max(.2,Math.abs(Math.cos(k*4))))})`} opacity={1-ez((k-.85)/.15)}><Page n={i}/></g>})}
  <Table/>
  <path d={el(560,TY+8,150,13)} fill="#a4442c" opacity={.6}/><BossHat x={560} y={TY-22} s={.92} a={-4}/>
  <g transform={`translate(842,${TY+4}) scale(1,${f1(1-.08*bump)})`}><path d={el(0,4,112,11)} fill="#a4442c" opacity={.6}/>
   {snap<1&&<><path d="M-88,-96H88V-84H-88Z" fill="#0c2c64"/><g transform={`translate(-92,-96) rotate(${f1(lid)})`}><path d="M0,0V-30Q0,-46 18,-46H166Q184,-46 184,-30V0Z" fill="#4ce4d4"/><path d="M0,0V-12H184V0Z" fill="#0c7894"/></g></>}
   <path d={bx(-92,-96,184,100,16)} fill="#14b4b8"/><path d={bx(40,-96,52,100,16)} fill="#0c7894"/>
   {snap>=1&&<><path d={bx(-100,-132,200,50,20)} fill="#4ce4d4"/><path d={bx(-100,-96,200,14,7)} fill="#0c7894"/></>}
   <path d={bx(-30,-84,56,56,14)} fill="#ffd02c"/><path d={el(-2,-62,9)+bx(-6,-62,8,22,3)} fill="#3c1280"/></g>
  {t>c3+.1&&(()=>{const app=go(t,c3+.1,.3),x=lp(840,1100,ez(kf))+14*S(kf*9),y=lp(TY-58,200,ez(kf))-80*S(kf*PI*.5)*go(t,c3+.3,.3)*(1-kf*.4),op=go(t,c3+.4,.3),fl=S(t*13)*28;
   return <g transform={`translate(${f1(x)},${f1(y)}) rotate(${f1(-12*kf+6*S(t*5)*kf)}) scale(${f1(app)})`}>{op>0&&[-1,1].map(m=><g key={m} transform={`translate(${m*6},-6) scale(${f1(m*op)},${f1(op)}) rotate(${f1(-18+fl*kf)})`}><path d="M0,0C24,-50 70,-62 104,-52C92,-40 96,-30 82,-26C84,-14 72,-8 58,-10C52,4 22,8 0,0Z" fill="#fff6ee"/><path d="M10,-6Q42,-30 82,-38" {...RD} stroke="#d8bcf0" strokeWidth={6}/></g>)}<g transform="rotate(8)"><path d={el(-30,0,24)} fill="none" stroke="#ffd02c" strokeWidth={15}/><path d="M-8,0H50M30,0V18M48,0V22" {...RD} stroke="#ffd02c" strokeWidth={14}/></g></g>})()}
 </Zoom></Room></Full>};
export const andrea38:any={tw_unname:unname,tw_doors:doors,tw_silent:silent};
export const andrea38Colors:any={tw_unname:'#f0445c',tw_doors:'#f0445c',tw_silent:'#f0445c'};
