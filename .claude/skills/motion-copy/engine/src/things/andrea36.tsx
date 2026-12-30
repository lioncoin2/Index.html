import React from 'react';
import {Full,go,mix,Say} from './kit';
import {Boss,BossHead,Officer,STRIDE} from './andreacast';
import {Field,Disc,TownMass} from './calm';
/** THE BORROWED NAME, part 36, look `rich`, drawn as calm places from the start: who the man is and that he runs (an_fugitive).
 * cues = [start, boss, sentence, bombs, second line, "single day", "years", "police"]; no victims are drawn, ten candles stand for them.
 * <Candle x y s t k={0..1 lit}/>  <SmokeTower x y s u={seconds since the flash} t/>  <NightCorner id t at years>people</NightCorner>  single pieces */
const S=Math.sin,N=(n:number)=>Array.from({length:Math.max(0,n)},(_,i)=>i),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,ez=(k:number)=>k*k*(3-2*k),f1=(v:number)=>String(Math.round(v*10)/10),RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const};
const el=(x:number,y:number,a:number,b=a)=>`M${f1(x-a)},${f1(y)}a${f1(a)},${f1(b)} 0 1 1 ${f1(2*a)},0a${f1(a)},${f1(b)} 0 1 1 ${f1(-2*a)},0Z`,bx=(x:number,y:number,w:number,h:number,r=8)=>`M${f1(x+r)},${f1(y)}h${f1(w-2*r)}q${r},0 ${r},${r}v${f1(h-2*r)}q0,${r} ${-r},${r}h${f1(-(w-2*r))}q${-r},0 ${-r},${-r}v${f1(-(h-2*r))}q0,${-r} ${r},${-r}Z`;
const Zoom=({at,children}:any)=><g transform={`translate(640,360) scale(${at[2].toFixed(4)}) translate(${f1(-at[0])},${f1(-at[1])})`}>{children}</g>;
export const Candle=({x,y,s=1,t=0,k=1}:any)=>{const w=S(t*5+x)*3,h=k*(1+.08*S(t*9+x));return <g transform={`translate(${f1(x)},${f1(y)}) scale(${s})`}>{k>0&&<circle cx={0} cy={-104} r={f1(64*k)} fill="#ffd45c" opacity={.2}/>}<path d="M-17,0V-72Q-17,-80 -9,-80H9Q17,-80 17,-72V0Z" fill="#fff0e0"/><path d="M6,-80H9Q17,-80 17,-72V0H4Z" fill="#ffb4a4"/><path d="M0,-80V-90" {...RD} stroke="#5c1450" strokeWidth={4}/>{k>0&&<g transform={`translate(0,-88) scale(${h.toFixed(3)})`}><path d={`M0,4C-16,-2 -14,-20 ${f1(w)},-42C14,-20 16,-2 0,4Z`} fill="#ffb02c"/><path d={`M0,2C-8,-2 -7,-12 ${f1(w*.6)},-23C7,-12 8,-2 0,2Z`} fill="#fff6b4"/></g>}</g>};
/** a flash behind the roofs, then a slow tower of smoke with a lit side */
export const SmokeTower=({x,y,s=1,u,t=0}:any)=>{if(u<=0)return null;const g=1-Math.exp(-u*1.5),fl=Math.exp(-u*3.4),B=[[0,-10,70],[-34,-80,62],[36,-120,66],[-12,-190,76],[44,-240,58],[-40,-262,54],[4,-310,48]];return <g transform={`translate(${x},${y}) scale(${s})`}><circle cx={0} cy={-30} r={f1(130+240*(1-fl))} fill="#ffe08c" opacity={(.9*fl).toFixed(3)}/><circle cx={0} cy={-10} r={f1(150*g)} fill="#ff8a3c" opacity={.5}/>{['#a81c5c','#e84860'].map((c,j)=><path key={c} d={B.map(([a,b,r],i)=>el(a*g-j*(12+r*.12)+4*S(t*.8+i),b*g-j*6,r*(.35+.65*g)*(j?.78:1))).join('')} fill={c}/>)}</g>};
/** four gloved fingers over an edge, y = the edge; the hand itself is behind it */
const Fingers=({x,y,f=1,k=1}:any)=><g transform={`translate(${x},${f1(y)}) scale(${f},1)`}><path d="M-88,2Q-84,-34 -40,-40Q20,-48 66,-34Q92,-26 92,2Z" fill="#f08c28" opacity={k}/>{[[-64,54,-5],[-20,66,-1],[24,63,3],[66,48,8]].map(([a,h,r],i)=>{const q=cl(k*1.6-i*.2);return q>0&&<g key={i} transform={`translate(${a},0) rotate(${r})`}><path d={bx(-20,-34,40,34+h*q,19)} fill="#ffc83c"/><path d={bx(7,-28,12,24+h*q,6)} fill="#f08c28"/><path d="M-9,-18Q-10,-24 -4,-25" {...RD} stroke="#fff2b0" strokeWidth={6}/></g>})}</g>;

/** two house walls with a lane between them, moon light; the light cone of the police is handed in */
export const NightCorner=({id,at,cone,back,children}:any)=><><Field id={id+'n'} c={['#101c7c','#1c44b8','#2c84d8']}/><Zoom at={at}><Disc x={620} y={130} r={74} c="#fff4c0" h="#8cd4ff" o={.2}/><g opacity={.55}><TownMass y={560} c="#1c50c0" lit="#1c50c0"/></g>{back}<path d="M-400,560H1700V1000H-400Z" fill="#1c3ca8"/><path d="M-400,560H1700V574H-400Z" fill="#4c8cf0"/>{cone}{children}</Zoom></>;
const Wall=({x,w,c,d,door}:any)=><g><path d={`M${x},-200H${x+w}V684H${x}Z`} fill={c}/><path d={`M${x+w-34},-200H${x+w}V684H${x+w-34}Z`} fill={d}/>{door&&<path d={`M${door-62},640V430a62,62 0 0 1 124,0V684Z`} fill={d}/>}</g>;

const fugitive=({l,t,id}:any)=>{const [,c1=3.6,c2=5.4,c3=6.7,c4=9.06,c5=10.6,c6=13,c7=16.4]=l?.cues||[],q1=c2-.25,q2=c4-.1,q3=c6-.45;
 if(t<q1){// he comes up behind the town: the head first, then the hands on the roofs, then he leans over it
  const up=go(t,.15,1.5),hd=go(t,1.25,.45),ln=go(t,c1-.1,1.1),y=lp(860,318,up)+4*S(t*1.1)-14*ln,s=lp(.62,.7,ln),lk=t<1.7?[0,.1]:t<c1?[-.8,.25]:t<c1+.9?[.7,.3]:[0,.15],out=(i:number)=>1-go(t,c1+.1+i*.22,.25);
  return <Full><Field id={id} c={['#94124c','#d02c50','#f8704c']}/><Zoom at={[640,360-6*ln,1+.035*ln]}><Disc x={640} y={300} r={250} c="#ff7c5c" h="#ffd08c" o={.16}/>
   <BossHead id={id+'h'} t={t} x={640} y={y} s={s} look={lk} lid={.14+.2*ln} cold={1}/>
   <g transform={`translate(0,${f1(6*ln)})`}>   <path d="M-60,800V486Q-60,474 -46,474H300Q314,474 314,488V560H470V528Q470,516 484,516H760Q774,516 774,530V566H952V466Q952,452 966,452H1340V800Z" fill="#6c1478"/><path d="M-60,800V640H360V606H640V650H900V612H1340V800Z" fill="#4c1068"/>
   {[[60,560],[560,574],[690,574],[1210,540]].map(([a,b],i)=><path key={i} d={`M${a-20},${b+30}V${b-6}a20,20 0 0 1 40,0V${b+30}Z`} fill={mix('#4c1068','#ffd04c',out(i))}/>)}<Fingers x={196} y={474} k={hd}/><Fingers x={1070} y={452} f={-1} k={hd}/></g></Zoom>
   <g opacity={go(t,1.55,.35)} transform={`translate(0,${f1(16*(1-go(t,1.55,.45)))})`}><path d={bx(318,628,644,66,33)} fill="#fff2dc"/><Say x={640} y={674} s={38} c="#8c1450">MATTEO MESSINA DENARO</Say></g></Full>}
 if(t<q2){// three flashes behind the roofs; the sentence; ten candles
  const u=t-q1,pg=go(t,q1+.1,.5),st=go(t,c2+.55,.16),X=[190,480,770],T0=[c3-.05,c3+.28,c3+.6];
  return <Full><Field id={id} c={['#4c0c68','#a81c5c','#f46048']}/><Zoom at={[640,360,1+.012*u]}>
   {X.map((x,i)=><SmokeTower key={i} x={x} y={452} s={[.86,1.02,.8][i]} u={t-T0[i]} t={t}/>)}
   <path d="M-60,800V470H130V430H330V476H470L540,416L610,476H720V440H880V486H1040V446H1340V800Z" fill="#5c1470"/><path d="M-60,566H1340V800H-60Z" fill="#3c0c5c"/>
   {N(10).map(i=><Candle key={i} x={118+i*116} y={676} s={.92} t={t} k={go(t,c3+.75+i*.09,.3)}/>)}</Zoom>
   {/* the paper of the court */}<g transform={`translate(${f1(lp(1060,1066,pg))},${f1(lp(-260,196,pg))}) rotate(${f1(4+1.2*S(t*1.3))})`}><path d={bx(-150,-160,316,336,16)} fill="#5c1470" opacity={.5}/><path d={bx(-160,-170,316,336,16)} fill="#fff4e4"/><path d={bx(-124,-134,150,18,9)+bx(-124,-98,240,12,6)+bx(-124,-74,206,12,6)} fill="#e8b4c4"/><g transform={`rotate(-9) scale(${(2.1-1.1*st).toFixed(3)})`} opacity={cl(st*3)}><path d={bx(-132,-34,264,118,16)} {...RD} stroke="#e01c50" strokeWidth={10}/><Say x={0} y={20} s={48} c="#e01c50">LIFE</Say><Say x={0} y={64} s={36} c="#e01c50">IN PRISON</Say></g></g></Full>}
 if(t<q3){// the cell waits, made up and empty; he looks in from OUTSIDE, tips his hat and is gone
  const u=t-q2,rise=go(t,q2+.75,.7)*(1-go(t,c5+1.0,.45)),lk=t<c5?[.5,.5]:[-.4,.1],a=go(t,q2+.1,1.4);
  return <Full><Field id={id} c={['#085c74','#0a7c88','#10989c']}/><Zoom at={[640,350,1.02+.05*a]}><path d="M-300,590H1600V1000H-300Z" fill="#086478"/><path d="M-300,590H1600V604H-300Z" fill="#6cece0"/>
   <clipPath id={id+'w'}><path d="M450,430V220a190,190 0 0 1 380,0V430Z"/></clipPath><path d="M418,444V220a222,222 0 0 1 444,0V444Z" fill="#086478"/><g clipPath={`url(#${id}w)`}><rect x={440} y={0} width={400} height={440} fill="#ffb03c"/><circle cx={760} cy={130} r={56} fill="#fff4b0"/><path d="M440,380Q640,330 840,384V440H440Z" fill="#ff7c50"/><BossHead id={id+'h'} t={t} x={640} y={lp(640,278,rise)} s={.36} look={lk} lid={.1} cold={1} lift={go(t,c5+.35,.3)}/></g>
   {[545,640,735].map(x=><path key={x} d={`M${x},${x===640?30:54}V430`} {...RD} stroke="#0c4c64" strokeWidth={17}/>)}<path d={bx(404,428,472,28,12)} fill="#7cf4e4"/>
   {/* the bed nobody slept in, the plate with his name */}<path d="M150,560V640M470,560V640" {...RD} stroke="#ff8c3c" strokeWidth={18}/><path d={bx(128,528,366,36,14)} fill="#ff8c3c"/><path d={bx(136,474,350,62,26)} fill="#fff4ec"/><path d={bx(262,466,226,74,22)} fill="#ff5c84"/><path d={el(196,480,46,26)} fill="#ffffff"/>
   <g transform={`translate(1030,${f1(lp(170,190,go(t,q2+.35,.4)))}) rotate(${f1(3*S(t*1.4)*Math.exp(-u*.5))})`}><path d="M-90,-60L0,-130L90,-60" {...RD} stroke="#0c4c64" strokeWidth={7}/><circle cx={0} cy={-132} r={11} fill="#ffd44c"/><path d={bx(-140,-64,292,134,16)} fill="#0c4c64" opacity={.45}/><path d={bx(-146,-70,292,134,16)} fill="#fff4dc"/><Say x={0} y={-12} s={34} c="#0c6478">DAYS SERVED</Say><Say x={0} y={48} s={58} c="#e8285c">0</Say></g>
   <path d="M900,640L930,604H1140L1170,640Z" fill="#0c4c64" opacity={.25}/><path d="M960,520L950,612M1090,520L1100,612" {...RD} stroke="#ffb43c" strokeWidth={15}/><path d={bx(934,500,182,30,13)} fill="#ffd44c"/></Zoom></Full>}
 // on the run: the light looks for him, he goes from corner to corner, the years go by
 const u=t-q3,D=(l?.dur||17.4)-q3,yr=Math.min(2023,Math.floor(lp(1993,2023.99,ez(cl((t-c6+.1)/(D-1.1)))))),r1=ez(cl((u-.45)/1.5)),r2=ez(cl((u-2.45)/1.6)),s=.86,XB=(q:number)=>330+300*ez(cl((q-.45)/1.5))+500*ez(cl((q-2.45)/1.6)),xb=XB(u),wk=(xb-330)/(s*STRIDE.boss),mv=(r1>0&&r1<1)||(r2>0&&r2<1)?1:0,g1=mv?cl(Math.min(r1>0&&r1<1?Math.min(r1,1-r1):9,r2>0&&r2<1?Math.min(r2,1-r2):9)*9):0,
  /* the light is always one step behind him */bmX=Math.min(860,XB(Math.max(0,u-.75))-235+36*S(u*1.7)),on=cl(u*4),px=lp(-200,190,ez(cl((t-c7+.55)/1.1))),pw=(px+200)/(.8*150);
 return <Full><NightCorner id={id} at={[640,360,1+.03*ez(cl(u/4))]} cone={<g opacity={on}><path d={`M${f1(bmX-150)},640L-260,250V210L${f1(bmX+150)},600Z`} fill="#fff4a4" opacity={.2}/><path d={el(bmX,634,176,34)} fill="#fff4a4" opacity={.6}/></g>}>
  <path d={el(xb+8,650,104,14)} fill="#0c1c74" opacity={.5}/><Boss id={id+'b'} t={t} x={xb} y={648} s={s} walk={wk} go={g1} look={t<c7?[-.9,0]:[-1,-.1]} lid={.05} cold={1}/>
  {px>-190&&<><path d={el(px+6,676,90,13)} fill="#0c1c74" opacity={.5}/><Officer id={id+'o'} t={t} who={0} x={px} y={674} s={.8} walk={pw} go={px<188?1:0} look={[1,0]} arms="point"/></>}
  <Wall x={980} w={700} c="#5c34d0" d="#4420a8"/></NightCorner>
  <g transform="translate(1128,190)"><path d={bx(-116,-56,232,104,22)} fill="#fff4dc"/><Say x={0} y={24} s={70} c="#e8285c">{String(yr)}</Say></g></Full>};
export const andrea36:any={an_fugitive:fugitive};
export const andrea36Colors:any={an_fugitive:'#f0445c'};
