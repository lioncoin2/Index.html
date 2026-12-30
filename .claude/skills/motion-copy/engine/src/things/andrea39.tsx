import React from 'react';
import {Full,go,Say} from './kit';
import {BossHat,BossHead,CoinMan,Officer,NameTag,STRIDE,placeOf} from './andreacast';
import {Gent} from './andrea31';
import {tubeOf} from './bodies';
import {Field,Disc,TownMass,Rise} from './calm';
/** THE BORROWED NAME, part 39, first two minutes in the order of the audio, calm places.
 * tw_money cues = [start, money, "In 2026", nine, Companies, villas, gold, bank, "A share", deny]
 * tw_wash  cues = [start, borrows, walks, clean] */
const S=Math.sin,PI=Math.PI,N=(n:number)=>Array.from({length:n},(_,i)=>i),f1=(v:number)=>String(Math.round(v*10)/10),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const};
const el=(x:number,y:number,a:number,b=a)=>`M${f1(x-a)},${f1(y)}a${f1(a)},${f1(b)} 0 1 1 ${f1(2*a)},0a${f1(a)},${f1(b)} 0 1 1 ${f1(-2*a)},0Z`,bx=(x:number,y:number,w:number,h:number,r=8)=>`M${f1(x+r)},${f1(y)}h${f1(w-2*r)}q${r},0 ${r},${r}v${f1(h-2*r)}q0,${r} ${-r},${r}h${f1(-(w-2*r))}q${-r},0 ${-r},${-r}v${f1(-(h-2*r))}q0,${-r} ${r},${-r}Z`;
const Zoom=({at,children}:any)=><g transform={`translate(640,360) scale(${at[2].toFixed(4)}) translate(${f1(-at[0])},${f1(-at[1])})`}>{children}</g>;
const Sh=({x,y,a,b=a*.14,c='#12084c',o=.35}:any)=><path d={el(x,y,a,b)} fill={c} opacity={o}/>;

/** CoinMan with parts taken off: the moustache on its string, the hat, the far arm */
const coin=(p:any,{tache=false,hat=false,far=false}:any)=>{const walk=(e:any):any=>{if(!React.isValidElement(e))return e;const q:any=e.props;
  if(tache&&e.type===React.Fragment){const k:any=React.Children.toArray(q.children)[0];if(k?.props?.stroke==='#a43ce4')return null}
  if(hat&&e.type===BossHat)return null;
  return q.children===undefined?e:React.cloneElement(e,{},...(Array.isArray(q.children)?q.children.map(walk):[walk(q.children)]))};
 const root:any=(CoinMan as any)(p),kids=React.Children.toArray(root.props.children);return walk(React.cloneElement(root,{},...(far?kids.slice(1):kids)))};
const Mouth=({o=0}:any)=>o>.05?<path d={el(34,-210,14,12*o)} fill="#8c1c3c"/>:<path d="M16,-212Q34,-202 52,-214" {...RD} stroke="#a42c3c" strokeWidth={7}/>;

/** the far arm raised: one bent sausage from the shoulder to the mouth, a finger on the lips (coin numbers) */
const Shush=({k=1}:any)=>{const wx=lp(128,66,k),wy=lp(-112,-148,k),d=`M96,-216Q${f1(lp(150,178,k))},${f1(lp(-170,-112,k))} ${f1(wx)},${f1(wy)}`;return <g data-fg="1"><path d={d} {...RD} stroke="#5c2cc4" strokeWidth={33}/><path d={d} {...RD} stroke="#8c5cf0" strokeWidth={25}/>
  <g transform={`translate(${f1(wx-66)},${f1(wy+148)})`}><path d={el(72,-146,11,19)} fill="#a4a8f0"/><path d={el(52,-160,22,21)} fill="#f2f2ff"/><path d={tubeOf([[46,-172,11],[37,-226,9.5]])} fill="#ffffff"/><path d="M38,-160H62M40,-148H60" {...RD} stroke="#a4a8f0" strokeWidth={4.5}/></g></g>};
const Table=()=><g><path d="M70,600L96,760H170L190,600ZM1120,600L1140,760H1214L1240,600Z" fill="#8c2478"/><path d={bx(20,566,1500,92,30)} fill="#c83c84"/><path d="M20,626H1520V628q0,30 -30,30H50q-30,0 -30,-30Z" fill="#9c2878"/></g>;
/** shot 1: the hat on the table, the coin under it */
const hide=(t:number,c1:number,end:number,id:string)=>{const peek=go(t,c1-1.5,.45),push=go(t,c1-.2,.55),tip=go(t,c1+.3,.55),
  hx=lp(640,215,tip),hy=lp(lp(lp(496,436,peek),170,push),492,tip)-90*S(PI*tip),ha=-4*peek*(1-push)+lp(0,-9,tip)*S(PI*Math.min(1,tip*1.4)),
  hs=2.7-.35*tip,s=1.16,T1=c1+1.2,u=cl((t-T1)/(end-T1)),x0=740,x=x0+330*u*u*(1.5-.5*u),wk=(x-x0)/(s*STRIDE.coin),
  y=lp(1010,592,push),sh=go(t,c1+.45,.4),lk=t<c1+.7?[.1,0]:t<c1+.95?[-1,.05]:t<c1+1.2?[1,.05]:[.8,.1],bl=peek*cl(1-push*2.5);
 const who={id:id+'c',t,x,y,s,walk:wk,go:go(t,T1,.25),look:lk,lid:.08,tag:0};
 return <Full><Field id={id} c={['#1e1064','#34189c','#4a26a8']}/><Zoom at={[640,360,1+.035*go(t,0,3)]}>
  <path d="M400,-60H880L1150,620H130Z" fill="#9c7cff" opacity={.16}/><Table/><path d={el(640,600,520,44)} fill="#ff9cc8" opacity={.4}/>
  <Sh x={hx} y={594} a={360*hs/2.7} b={34} o={.4*(1-push*(1-tip))}/>
  {bl>0&&<g opacity={cl(bl*3)}><path d="M320,520Q640,470 960,520Q970,590 640,596Q310,590 320,520Z" fill="#160848"/>{[598,682].map((ex,i)=>{const o=Math.max(.1,(S(t*1.3)>.97?0:1)*peek),gx=S((t-c1+1.1)*2.6)*10*go(t,c1-1.1,.3);return <g key={i}><ellipse cx={ex} cy={548} rx={28} ry={f1(30*o)} fill="#fffdf0"/><circle cx={f1(ex+gx)} cy={550} r={f1(13*o)} fill="#2c1078"/><circle cx={f1(ex+gx+4)} cy={545} r={f1(4*o)} fill="#fff"/></g>})}</g>}
  {push>0&&<><Sh x={x} y={594} a={130} o={.4*push}/><clipPath id={id+'u'}><rect x={-100} y={-200} width={1700} height={798}/></clipPath><g clipPath={`url(#${id}u)`}>{coin(who,{tache:true,hat:true,far:sh>0})}<g transform={`translate(${f1(x)},${f1(y)}) scale(${s})`}><Mouth/>{sh>0&&<Shush k={sh}/>}</g></g></>}
  <BossHat x={hx} y={hy} s={hs} a={ha}/></Zoom></Full>};

const LAND:any[]=[[560,300,100,70,'#ff7c6c','#d84868'],[770,255,92,62,'#ffb43c','#e87c24'],[985,300,110,70,'#8c6cf4','#6440d0'],[1170,385,80,84,'#f0609c','#c43480'],[620,455,108,72,'#9cdc4c','#5cac34'],[850,420,96,76,'#4c9cf8','#2c6cd8'],[1020,495,98,68,'#ffd84c','#f0a02c'],[745,600,104,62,'#d864e0','#a838bc'],[1140,610,96,64,'#ff8c3c','#dc5c28']];
const land=(x:number,y:number,a:number,b:number,i:number)=>{const P=N(7).map(j=>{const g=j/7*2*PI+i,r=1+.2*S(j*2.7+i*1.9);return [x+Math.cos(g)*a*r,y+S(g)*b*r]}),m=(p:number[],q:number[])=>[(p[0]+q[0])/2,(p[1]+q[1])/2],st=m(P[6],P[0]);return `M${f1(st[0])},${f1(st[1])}`+P.map((p,j)=>{const n=m(p,P[(j+1)%7]);return `Q${f1(p[0])},${f1(p[1])} ${f1(n[0])},${f1(n[1])}`}).join('')+'Z'};
const Coin=({x,y,r,o=1}:any)=><g><ellipse cx={x} cy={y} rx={r} ry={r} fill="#ffd02c"/><path d={`M${f1(x+r*.6)},${f1(y-r*.8)}A${r},${r} 0 0 1 ${f1(x-r*.6)},${f1(y+r*.8)}Q${f1(x+r*1.1)},${f1(y+r*.7)} ${f1(x+r*.6)},${f1(y-r*.8)}Z`} fill="#f09418"/><circle cx={x} cy={y} r={r*.66} fill="none" stroke="#fff07c" strokeWidth={r*.14}/></g>;
/** shot 2: the sea with nine lands, the glass goes over them */
const map=(T_:number,c2:number,c3:number,id:string)=>{const A=c2-.15,w=(v:number)=>A+(v-6.65)*(c3-A)/6,t=6.65+(T_-A)*6/(c3-A),pl=lp(c2,c3,.46),order=[0,4,7,5,1,2,3,6,8],T=(k:number)=>7.0+k*.55,lit=(i:number)=>{const k=order.indexOf(i);return k<6?go(t,T(k),.35):go(t,T(6)+(k-6)*.5,.35)},all=go(T_,c3-.1,.35),
  keys=[[6.65,470,330],[7.0,560,300],[7.55,620,450],[8.1,745,590],[8.65,850,420],[9.2,770,260],[9.75,985,300],[10.3,1090,360],[10.8,1030,480],[11.3,1090,560],[12.2,880,400]];
 let i=0;while(i<keys.length-2&&t>keys[i+1][0])i++;const a=keys[i],b=keys[i+1],k=go(t,a[0],b[0]-a[0]),gx=lp(a[1],b[1],k),gy=lp(a[2],b[2],k);
 const s=1.3,ox=lp(90,330,cl((gx-520)/600))-50*(1-go(t,6.55,.5)),oy=1090+4*S(t*1.6),[hx,hy]=placeOf(0,'point',{x:ox,y:oy,s}),ang=Math.atan2(gy-hy,gx-hx),R=104,ex=gx-Math.cos(ang)*R,ey=gy-S(ang)*R;
 return <Full><Field id={id} c={['#075468','#0a6c80','#0c8490']}/><Zoom at={[640,360,1]}>
  <path d="M-40,470Q300,430 640,500T1340,470V760H-40Z" fill="#0c7488" opacity={.7}/>
  {LAND.map(([x,y,a,b,c,d],i)=>{const q=lit(i),pop=1+.08*all*S(PI*cl((T_-c3+.1)/.6));return <g key={i}><path d={land(x+6,y+12,a,b,i)} fill="#04384c" opacity={.45}/><path d={land(x,y,a,b,i)} fill={d}/><path d={land(x-6,y-7,a*.88,b*.86,i)} fill={c}/>{q>0&&<g transform={`translate(${x},${y}) scale(${(q*pop).toFixed(3)})`}><circle r={52+10*all} fill="#fff6a4" opacity={.3+.12*all}/><Coin x={0} y={0} r={34}/></g>}</g>})}
  <Officer id={id+'o'} t={t} who={0} x={ox} y={oy} s={s} look={[1,gy<360?-.5:.1]} arms="point"/>
  <path d={`M${f1(hx-Math.cos(ang)*30)},${f1(hy-S(ang)*30)}L${f1(ex)},${f1(ey)}`} {...RD} stroke="#ff5c84" strokeWidth={28}/><circle cx={gx} cy={gy} r={R} fill="#c8f8ff" opacity={.26}/><circle cx={gx} cy={gy} r={R} fill="none" stroke="#ffd44c" strokeWidth={22}/><path d={`M${f1(gx-66)},${f1(gy-24)}Q${f1(gx-50)},${f1(gy-66)} ${f1(gx-6)},${f1(gy-74)}`} {...RD} stroke="#fff" strokeWidth={12}/>
  <circle cx={f1(hx+4)} cy={f1(hy+2)} r={19} fill="#f2f2ff"/><path d={`M${f1(hx-8)},${f1(hy-6)}h22M${f1(hx-8)},${f1(hy+8)}h22`} {...RD} stroke="#a4a8f0" strokeWidth={5}/></Zoom>
  {T_>pl&&<g transform={`translate(640,104) scale(${f1(.7+.3*go(T_,pl,.4))})`} opacity={go(T_,pl,.25)}><path d={bx(-388,-62,790,136,44)} fill="#04384c" opacity={.45}/><path d={bx(-396,-70,790,136,44)} fill="#fff4dc"/><Say x={0} y={28} s={78} c="#d8245c">200 MILLION € +</Say></g>}</Full>};

const Face=({x,y,t,k=1,lk=0}:any)=><g transform={`translate(${x},${f1(y)}) scale(${k})`}><Coin x={0} y={0} r={46}/>{[-15,17].map(e=><g key={e}><ellipse cx={e} cy={-4} rx={12} ry={f1(S(t*1.7+x)>.96?3:15)} fill="#fff"/><circle cx={f1(e+4*S(t*1.4+x)+lk)} cy={-3} r={S(t*1.7+x)>.96?0:7} fill="#2c1078"/></g>)}<path d="M-12,20Q2,30 16,19" {...RD} stroke="#a42c3c" strokeWidth={6}/></g>;
/** shot 3: office house, villa, gold, a piece of the bank */
const owns=(t:number,c:number[],from:number,id:string)=>{const [c4,c5,c6,c7]=c,G=620,up=(a:number)=>go(t,a-.2,.5),
  Item=({x,a,pk,w,k=1,ky=1,children}:any)=>{const u=up(a),face=go(t,a+.18,.35);return u>0?<g transform={`translate(${x},0)`}><Sh x={0} y={G+6} a={w*u} b={18}/><clipPath id={id+'g'+x}><rect x={-200} y={-100} width={400} height={G+106}/></clipPath><g clipPath={`url(#${id}g${x})`}><g transform={`translate(0,${f1((1-u)*520+G)}) scale(${k},${ky}) translate(0,${-G})`}>{pk&&<Face x={pk[0]} y={pk[1]+(1-face)*80} t={t}/>}{children}</g></g></g>:null};
 const out=go(t,c7+.1,.45),R=124,r=36,T=330,B=558,P=(g:number,y:number,m=1)=>`${f1(R*m*Math.cos(g*PI/180))},${f1(y+r*m*S(g*PI/180))}`,g1=34,g2=80,
  Part=({a,b}:any)=><g><path d={`M${P(a,B)}A${R},${r} 0 0 1 ${P(b,B)}v30A${R},${r} 0 0 0 ${P(a,B+30)}Z`} fill="#ffd44c"/>{[14,52,100,134,166].filter(g=>g>a&&g<b).map(g=>{const [x,y]=P(g,0,.88).split(',').map(Number);return <g key={g}><path d={bx(x-13,T+26+y,26,B-T-22,11)} fill="#fff6e4"/><path d={bx(x+2,T+30+y,11,B-T-30,5)} fill="#f4a8b4"/></g>})}<path d={`M${P(a,T)}A${R},${r} 0 0 1 ${P(b,T)}v38A${R},${r} 0 0 0 ${P(a,T+38)}Z`} fill="#fff0d8"/></g>,
  apex=T-112;
 return <Full><Field id={id} c={['#8c1438','#b42444','#d84450']}/><Zoom at={[640,360,1+.012*go(t,from,c7-from+1)]}>
  <Disc x={640} y={230} r={210} c="#f4686c" h="#ffb08c" o={.14}/><path d={`M-60,${G}H1340V800H-60Z`} fill="#741058"/>
  <Item x={162} a={c4} w={146} k={1.06} ky={1.06} pk={[-6,150]}><path d={bx(-122,178,244,444,26)} fill="#4cc4f0"/><path d={bx(54,178,68,444,26)} fill="#2484cc"/><path d={bx(-134,166,268,44,18)} fill="#3454c8"/>{N(6).map(i=><path key={i} d={bx(-92+(i%2)*100,254+Math.floor(i/2)*92,70,58,14)} fill="#fff2a4"/>)}<path d={bx(-42,522,84,100,30)} fill="#3454c8"/></Item>
  <Item x={478} a={c5} w={156}><path d="M92,620C84,500 90,380 108,270L130,274C114,390 112,500 118,620Z" fill="#f09440"/>{[[-1,0],[1,0],[-.7,-1],[.7,-1],[0,-1.3]].map(([a,b],i)=><path key={i} d={`M118,272Q${118+a*34},${232+b*40} ${118+a*68},${278+b*46}Q${118+a*30},${262+b*22} 118,284Z`} fill={i%2?'#2cac5c':'#54d464'}/>)}
   <Face x={-34} y={t<c5?290:232} t={t}/><path d={bx(-144,274,226,348,30)} fill="#fff6fc"/><path d={bx(30,274,52,348,24)} fill="#e0c4f4"/><path d={bx(-156,254,250,42,18)} fill="#ff8c3c"/>{[-112,-22].map(x=><path key={x} d={`M${x},404V352a30,30 0 0 1 60,0V404Z`} fill="#5cd4f0"/>)}<path d={bx(-148,426,234,24,12)} fill="#ff8c3c"/><path d="M-66,620V516a35,35 0 0 1 70,0V620Z" fill="#8c48c8"/><path d={bx(-152,598,280,40,20)} fill="#28d4e4"/><path d="M-112,614Q-82,606 -52,614M20,620Q50,612 82,620" {...RD} stroke="#c8fcff" strokeWidth={7}/></Item>
  <Item x={798} a={c6} w={146} k={.93} ky={1.45}>{[[-72,540],[72,540],[0,458]].map(([x,y],i)=><g key={i} transform={`translate(${x},${y})`}><path d="M-86,80L-60,4Q-57,-2 -48,-2H48Q57,-2 60,4L86,80Z" fill="#ffc82c"/><path d="M28,-2H48Q57,-2 60,4L86,80H50Z" fill="#ee8c18"/><path d="M-52,16H28" {...RD} stroke="#fff4a4" strokeWidth={10}/></g>)}<g transform="translate(0,412) scale(1,.66)"><Face x={0} y={0} t={t} k={1.1}/></g></Item>
  <Item x={1096} a={c7} w={140}>
   <path d={el(0,B+30,R+10,r+4)} fill="#f0a02c"/><path d={el(0,B,R,r)} fill="#ffec94"/>
   <path d={bx(-92,T+30,184,B-T-20,30)} fill="#8c2c78"/><Face x={-30} y={492} t={t} k={1}/>
   {/* cut faces */}<path d={`M0,${apex}L${P(g2,T)}V${B+30}L0,${B+30}Z`} fill="#ff6c8c"/><path d={`M0,${apex}L${P(g1,T)}V${B+30}L0,${B+30}Z`} fill="#c42c78"/>
   <Part a={0} b={g1}/><Part a={g2} b={180}/>
   <path d={`M0,${apex}L${P(180,T,1.08)}A${f1(R*1.08)},${f1(r*1.08)} 0 0 0 ${P(g2,T,1.08)}Z`} fill="#8c6cf4"/><path d={`M0,${apex}L${P(g1,T,1.08)}A${f1(R*1.08)},${f1(r*1.08)} 0 0 0 ${P(0,T,1.08)}Z`} fill="#6c48d4"/>
   <g transform={`translate(${f1(42*out)},${f1(26*out)})`}><path d={`M0,${apex}L${P(g1,T)}V${B+30}L0,${B+30}Z`} fill="#ff6c8c"/><path d={`M0,${T+90}L${P(g1,T+90)}M0,${T+160}L${P(g1,T+160)}`} {...RD} stroke="#ffd44c" strokeWidth={12}/><Part a={g1} b={g2}/><path d={`M0,${apex}L${P(g1,T,1.08)}A${f1(R*1.08)},${f1(r*1.08)} 0 0 1 ${P(g2,T,1.08)}Z`} fill="#a88cff"/></g>
   {/* the sign with a coin */}<path d={bx(-7,apex-20,14,30,5)} fill="#ffd44c"/><path d={bx(-50,apex-106,100,92,26)} fill="#fff4dc"/><Coin x={0} y={apex-60} r={34}/></Item>
 </Zoom></Full>};
const Stack=({x,y,n,r=52}:any)=><g>{N(n).map(i=><g key={i}><path d={el(x+(i%2)*5,y-i*24,r,r*.36)} fill="#e8881c"/><path d={el(x+(i%2)*5,y-i*24-9,r,r*.36)} fill="#ffd02c"/><path d={el(x+(i%2)*5,y-i*24-9,r*.6,r*.2)} fill="#fff07c"/></g>)}</g>;
const Slice=({x,y,s=1}:any)=><g transform={`translate(${f1(x)},${f1(y)}) scale(${s})`}><Stack x={-52} y={-14} n={4} r={46}/><Stack x={34} y={-22} n={6} r={46}/><Stack x={-4} y={4} n={3} r={46}/></g>;
/** shot 4: a share goes toward the empty chair and stops half way */
const share=(t:number,c8:number,from:number,id:string)=>{const k=go(t,c8+.15,1.6),x=lp(430,700,k),q=go(t,c8+1.8,.4);
 return <Full><Field id={id} c={['#1c1470','#30249c','#4236b4']}/><Zoom at={[640,360,1+.03*go(t,from,3)]}>
  <Disc x={990} y={270} r={190} c="#5c4cd4" h="#a494ff" o={.16}/><path d="M-60,600H1340V800H-60Z" fill="#24146c"/>
  <Sh x={220} y={628} a={250} b={28}/><Stack x={90} y={600} n={8} r={66}/><Stack x={200} y={586} n={15} r={66}/><Stack x={310} y={606} n={9} r={66}/><Stack x={140} y={630} n={5} r={66}/><Stack x={262} y={636} n={4} r={66}/>
  {/* the belt */}<path d={bx(360,590,540,58,29)} fill="#7c5cf0"/><path d={bx(360,590,540,20,10)} fill="#b49cff"/>{N(6).map(i=><circle key={i} cx={392+i*95} cy={628} r={14} fill="#2c1c8c"/>)}
  {N(6).map(i=><circle key={i} cx={f1(530+i*64)} cy={600} r={9} fill="#fff4b0" opacity={go(t,c8+.3+i*.12,.25)}/>)}
  <Slice x={x} y={590} s={1.15}/>
  {/* the empty chair */}<Sh x={1070} y={668} a={170} b={22}/><path d={bx(1150,240,56,420,26)} fill="#c43c8c"/><path d={bx(1112,262,62,220,30)} fill="#ff6c9c"/><path d="M968,520V660M1176,520V660" {...RD} stroke="#c43c8c" strokeWidth={34}/><path d={bx(938,484,262,66,30)} fill="#ff6c9c"/><path d={bx(938,520,262,30,15)} fill="#c43c8c"/>
  <BossHat x={1048} y={462} s={1.12}/>
  {q>0&&<g transform={`translate(${f1(x)},${f1(300-10*S(t*3))}) scale(${f1(.6+.4*q)})`} opacity={q}><circle cx={0} cy={-46} r={82} fill="#fff4dc"/><Say x={0} y={-4} s={120} c="#d8245c">?</Say></g>}</Zoom></Full>};
const EDGE='#fff0d0',bare=(e:any):any=>{if(!React.isValidElement(e))return e;const q:any=e.props;if(q.fill===EDGE||q.stroke===EDGE||(q.fill==='#d86c5c'&&q.stroke==='#d86c5c'))return null;
 return q.children===undefined?e:React.cloneElement(e,{},...(Array.isArray(q.children)?q.children.map(bare):[bare(q.children)]))};
const Suit=(p:any)=>bare((Gent as any)(p));
/** a suited man who shakes his head and holds up both open hands */
const Denier=({id,t,v,x,y,s,at,ph}:any)=>{const u=go(t,at,.4),arm=[lp(100,138,u),lp(-150,-232,u)],env=go(t,at+.25,.2),sk=S((t-at)*8.5+ph)*env*(1-.55*go(t,at+1.3,.6)),br=1.5*S(t*1.9+ph);
 const P={id,t,v,arm,side:u>.5?-1:1,h:u>.5?'open':'rest',turn:lp(0,-22,u),stick:0,look:[sk*.8,0]};
 const all=(n:string,fl:number)=><g transform={`scale(${fl},1)`}><Suit {...P} id={id+n}/></g>,head='M-96,-480H96V-300H-96Z';
 return <g transform={`translate(${x},${f1(y+br)}) scale(${s})`}><clipPath id={id+'h'}><path d={head}/></clipPath><clipPath id={id+'r'}><path d={'M-300,-600H300V60H-300Z'+head} clipRule="evenodd"/></clipPath>
  <g clipPath={`url(#${id}r)`}>{all('m',-1)}{all('b',1)}</g><g transform={`translate(${f1(sk*9)},0) rotate(${f1(sk*5)} 0 -300)`}><g clipPath={`url(#${id}h)`}><Suit {...P} id={id+'k'}/></g></g></g>};
const deny=(t:number,c9:number,from:number,id:string)=><Full><Field id={id} c={['#1c1470','#30249c','#4236b4']}/><Zoom at={[640,360,1+.015*go(t,from,2.5)]}>
  <Disc x={640} y={260} r={230} c="#5c4cd4" h="#a494ff" o={.16}/><path d="M-60,640H1340V800H-60Z" fill="#24146c"/>
  {[225,640,1055].map(x=><Sh key={x} x={x} y={668} a={140} b={20} o={.55}/>)}
  <Denier id={id+'a'} t={t} v={2} x={225} y={662} s={1.08} at={c9-.55} ph={0}/><Denier id={id+'b'} t={t} v={1} x={640} y={668} s={1.14} at={c9-.35} ph={.7}/><Denier id={id+'c'} t={t} v={4} x={1055} y={662} s={1.08} at={c9-.15} ph={1.4}/></Zoom></Full>;
const money=({l,t,id}:any)=>{const [,c1=3.3,c2=5.88,c3=11.49,c4=13.11,c5=14.05,c6=14.71,c7=16.31,c8=17.44,c9=21.46]=l?.cues||[],A=c2-.15,B=c4-.5,C=c8-.15,D=c9-1.26;
 return t<A?hide(t,c1,A,id):t<B?map(t,c2,c3,id):t<C?owns(t,[c4,c5,c6,c7],B,id):t<D?share(t,c8,C,id):deny(t,c9,D,id)};
/** violet mud on the coin (coin numbers); n = how many are left */
const Stains=({n}:any)=><g>{[[-48,-262,26,20],[78,-172,24,18],[-38,-155,34,23],[-66,-208,17,22],[94,-228,14,19],[30,-130,22,13]].slice(0,n).map(([x,y,a,b],i)=><g key={i}><path d={land(x,y,a,b,i+2)} fill="#7c2c9c"/><circle cx={x+a*1.15} cy={y+b*.6} r={5+i%3*2} fill="#7c2c9c"/></g>)}</g>;
const Stache=({x,y,a=0}:any)=><g transform={`translate(${f1(x)},${f1(y)}) rotate(${f1(a)}) scale(1.05)`}><path d="M0,-12C-12,-18 -36,-14 -46,2C-34,14 -10,12 0,2C10,12 34,14 46,2C36,-14 12,-18 0,-12Z" fill="#ff8414"/><path d="M-46,2C-28,8 -10,6 0,-5C10,6 28,8 46,2C34,14 10,12 0,2C-10,12 -34,14 -46,2Z" fill="#e44c34"/></g>;
const Spark=({x,y,r}:any)=>r>1?<path d={`M${x},${f1(y-r)}Q${x},${y} ${f1(x+r)},${y}Q${x},${y} ${x},${f1(y+r)}Q${x},${y} ${f1(x-r)},${y}Q${x},${y} ${x},${f1(y-r)}Z`} fill="#fff"/>:null;
/** shot 1 of the wash: before the mirror the boss nods, the coin copies him */
const mirror=(t:number,c1:number,id:string)=>{const inB=go(t,c1-4.6,.6)*(1-go(t,c1-1.1,.55)),nod=S(PI*cl((t-c1+3.2)/.7))+S(PI*cl((t-c1+2.2)/.7)),
  tg=go(t,c1-.45,.6),ms=go(t,c1+.15,.55),s=1.12,x=360,y=668,W='M740,620V300a190,230 0 0 1 380,0V620Z';
 const who={id:id+'c',t,x,y,s,tag:0,tache:0,look:t<c1-4.6?[.8,0]:[1,-.15],lid:t>c1-4.4&&t<c1-3.3?0:.14};
 return <Full><Field id={id} c={['#5c1c94','#9c208c','#c42c80']}/><Zoom at={[640,360,1+.03*go(t,0,4)]}>
  <Disc x={930} y={250} r={230} c="#d84498" h="#ff8cc8" o={.14}/><path d="M-60,640H1340V800H-60Z" fill="#54147c"/>
  <Sh x={930} y={668} a={210} b={24}/><path d="M800,668L840,590M1060,668L1020,590" {...RD} stroke="#e8881c" strokeWidth={34}/><path d="M712,636V300a218,260 0 0 1 436,0V636Z" fill="#ffc83c"/><path d="M1056,100C1120,150 1148,220 1148,300V636H1096V300C1096,220 1084,150 1056,100Z" fill="#f09424"/>
  <clipPath id={id+'w'}><path d={W}/></clipPath><path d={W} fill="#7ce0f4"/><g clipPath={`url(#${id}w)`}><path d="M740,70H880L760,620H740Z" fill="#c8f8ff" opacity={.6}/>
   {inB<1&&<g opacity={1-inB}>{coin({...who,id:id+'m',x:935,y:646,s:.95,f:-1,look:[.8,0]},{tache:ms<1})}<g transform="translate(935,646) scale(-.95,.95)"><Stains n={6}/>{ms<1&&<Mouth/>}</g></g>}
   {inB>0&&<g opacity={inB}><rect x={740} y={60} width={380} height={580} fill="#3c1c8c"/><BossHead id={id+'h'} t={t} x={928} y={f1(360+26*nod)} s={.42} look={[-.8,.1+.6*nod]} lid={.08+.25*nod} cold={1}/></g>}</g>
  <Sh x={x} y={668} a={150}/>{coin(who,{tache:ms<1})}<g transform={`translate(${x},${y}) scale(${s})`}><Stains n={6}/>{ms<1&&<Mouth/>}
   {tg>0&&<g transform={`translate(${f1(lp(150,26,tg))},${f1(lp(-420,-186,tg)-50*S(PI*tg))})`}>{tg>.95&&<circle r={6} fill="#ff6458"/>}<NameTag w={104} name="M. ROSSI" swing={f1(14*S((t-c1)*9)*Math.exp(-Math.max(0,t-c1)*2)+2*S(t*2))}/></g>}
   {ms>0&&ms<1&&<Stache x={lp(190,30,ms)} y={lp(-150,-212,ms)-60*S(PI*ms)} a={f1(30*(1-ms))}/>}</g></Zoom></Full>};
const DOOR=[['#8c5cf0','#5c34c4','#b494ff'],['#ff5ca4','#c4307c','#ff9ccc'],['#24c4c4','#0c8c9c','#7cece4']];
/** a doorway seen from the front, 200 x 390: left post and open leaf behind the coin, right post in front of it */
const Back=({x,c}:any)=><g transform={`translate(${x},0)`}><Sh x={0} y={664} a={124} b={20}/><path d="M-70,650V360a70,70 0 0 1 140,0V676Z" fill="#ffffff" opacity={.2}/><path d="M-98,300L-138,284V672L-98,650Z" fill={c[2]}/><path d="M-138,284L-126,289V666L-138,672Z" fill={c[1]}/><circle cx={-124} cy={486} r={9} fill="#ffd44c"/><path d="M-100,650V360A100,100 0 0 1 0,260V290A70,70 0 0 0 -70,360V650Z" fill={c[0]}/><path d="M-80,650H-70V360A70,70 0 0 1 0,290V280A80,80 0 0 0 -80,360Z" fill={c[1]}/><path d="M-100,650L100,676V692L-100,664Z" fill={c[1]}/></g>;
const Front=({x,c}:any)=><g transform={`translate(${x},0)`}><path d="M100,676V360A100,100 0 0 0 0,260V290A70,70 0 0 1 70,360V676Z" fill={c[0]}/><path d="M100,676V360A100,100 0 0 0 40,268C66,290 80,320 80,360V676Z" fill={c[1]}/></g>;
const doors=(t:number,c2:number,c3:number,id:string)=>{const X=[290,565,840],s=.8,x0=140,x1=1090,T0=c2+.1,T1=c3+.25,u=cl((t-T0)/(T1-T0)),m=u<.1?u*u/.18:u>.9?.9-(1-u)*(1-u)/.18:u-.05,x=x0+(x1-x0)*m/.9,
  gg=Math.min(go(t,T0,.3),1-go(t,T1-.3,.3)),y=660,clean=go(t,c3-.1,.7),bow=S(PI*go(t,c3+.3,.9)),sp=go(t,c3+.05,.35)*(.8+.2*S(t*6));
 const who={id:id+'c',t,x,y,s,tag:0,tache:0,walk:(x-x0)/(s*STRIDE.coin),go:gg,look:t>c3?[.3,.2+.6*bow]:[.8,0],lid:.1+.6*bow};
 return <Full><Field id={id} c={['#54188c','#8c2090','#bc2c80']}/><g opacity={clean}><Field id={id+'z'} c={['#087c90','#0ca0a8','#14bcb4']}/></g><Zoom at={[640,360,1]}>
  <Disc x={1120} y={340} r={lp(120,200,clean)} c={clean>.5?'#3cd4c8':'#c83c94'} h="#c8fff4" o={.2}/>
  <path d="M-60,620H1340V800H-60Z" fill="#48147c"/><path d="M-60,620H1340V800H-60Z" fill="#086478" opacity={clean}/>
  {X.map((d,i)=><Back key={i} x={d} c={DOOR[i]}/>)}<Sh x={x} y={664} a={118}/>
  {[0,1,2,3].map(n=>{const lo=n?X[n-1]+85:-400,hi=n<3?X[n]+85:1700;return x+180>lo&&x-180<hi?<g key={n}><clipPath id={id+'s'+n}><rect x={lo} y={-100} width={hi-lo} height={900}/></clipPath><g clipPath={`url(#${id}s${n})`}>
  <g transform={`rotate(${f1(9*bow)} ${f1(x)} ${y-90})`}>{coin({...who,id:id+'c'+n},{hat:n>0})}<g transform={`translate(${f1(x)},${y}) scale(${s})`}>
   {n>=2&&<g><path d="M-92,-184Q-30,-160 10,-178L26,-150L44,-180Q80,-170 112,-196C96,-140 56,-108 12,-108C-36,-108 -74,-138 -92,-184Z" fill="#3454c8"/><path d="M10,-178L26,-150L44,-180L32,-114H16Z" fill="#fff"/></g>}
   <Stains n={[6,3,1,0][n]}/>
   {n<3&&<circle cx={26} cy={-190} r={6} fill="#ff6458"/>}<NameTag x={26} y={n>=3?-134:-186} w={n>=3?70:96} name="M. ROSSI" loop={n>=3?0:1} swing={f1(3*S(t*5))}/>
   {n>=3&&<g transform="translate(32,-174) scale(1.2)"><path d="M0,0L-30,-18Q-36,0 -30,18ZM0,0L30,-18Q36,0 30,18Z" fill="#e8245c" stroke="#e8245c" strokeWidth={6} strokeLinejoin="round"/><circle r={10} fill="#ff6c8c"/></g>}
   {n>0&&<g transform="translate(-4,-326) rotate(-7)" style={{filter:`hue-rotate(${[0,165,95,245][n]}deg)`}}><BossHat s={.92}/></g>}</g></g></g></g>:null})}
  {X.map((d,i)=><Front key={i} x={d} c={DOOR[i]}/>)}
  <Spark x={Math.round(x-118)} y={360} r={34*sp}/><Spark x={Math.round(x+125)} y={300} r={26*go(t,c3+.4,.35)}/><Spark x={Math.round(x+135)} y={540} r={20*go(t,c3+.75,.35)}/></Zoom></Full>};
const wash=({l,t,id}:any)=>{const [,c1=6.17,c2=7.47,c3=9.67]=l?.cues||[];return t<c2-.2?mirror(t,c1,id):doors(t,c2,c3,id)};
export const andrea39:any={tw_money:money,tw_wash:wash};
export const andrea39Colors:any={tw_money:'#f0445c',tw_wash:'#f0445c'};
