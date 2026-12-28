/* MOVED: eight scenes in which recorded movement (bodymove.tsx) drives the figures. Each shows one way to tie a move to things: travel, a camera that follows, steps and rungs from the contacts, a box between two hands. */
import React from 'react';
import {mix,R,LG,Full} from './kit';
import {Halo,Air,Corner} from './light';
import {Figure,Ground,rig,gripAt,crv,mul} from './figure';
import {BandSea,WideTree,RayBeam,Bank,Strips} from './parts';
import {CityRow,StreetLamp} from './matter';
import {Mesa,PaveWall} from './life';
import {FruitCrate} from './wheels';
import {PaperPile} from './works';
import {SwampArm} from './places';
import {Moved,moveAt,at,feetOf,lengthOf} from './bodymove';
type P2=number[];
const N=(n:number)=>new Array(Math.max(0,n)).fill(0).map((_:any,i:number)=>i),u=(i:string)=>`url(#${i})`,cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),ease=(v:number)=>{const k=cl(v);return k*k*(3-2*k)},lp=(a:number,b:number,k:number)=>a+(b-a)*k,poly=(p:P2[])=>'M'+p.map(q=>q[0]+','+q[1]).join('L')+'Z';
const LEG=118;
/** a block with a lit top, a front and a dark side */
const Block=({x,y,w,h,d=22,c,to='#ffe08c',sh='#8c3cf0',children}:any)=><g transform={`translate(${x},${y})`}><path d={poly([[0,0],[w,0],[w,-h],[0,-h]])} fill={c}/><path d={poly([[0,-h],[w,-h],[w-d,-h-d*.7],[d*.6,-h-d*.7]])} fill={mul(c,to,.5)}/><path d={poly([[w*.62,0],[w,0],[w,-h],[w*.8,-h]])} fill={mul(c,sh,.75)}/>{children}</g>;
/* people: no two alike, skin tones apart */
const WHO:Record<string,any>={
 mira:{skin:'#c46a42',hairc:'#5c1454',hair:'long',shape:'heart',top:'coat',c1:'#f4b42c',a:'#fff0c4',c2:'#28389c',c3:'#c4284c',long:.5},
 omar:{skin:'#8c4a34',hairc:'#241038',hair:'short',shape:'square',build:'broad',beard:'stubble',top:'tee',c1:'#fc4c5c',a:'#ffd45c',c2:'#1c3c94',c3:'#fff0d4'},
 lin:{skin:'#f0b48c',hairc:'#38144c',hair:'bob',shape:'round',top:'dress',c1:'#24a48c',a:'#fff0c4',c2:'#5c2480',c3:'#fc6c3c',long:.55},
 sami:{skin:'#e08c5c',hairc:'#7c2c1c',hair:'curls',shape:'pear',age:'child',top:'hoodie',c1:'#fc7c2c',a:'#ffe47c',c2:'#2c4cb4',c3:'#e4f0ff'},
 bo:{skin:'#a85c38',hairc:'#381040',hair:'fringe',shape:'long',build:'thin',top:'shirt',c1:'#5c6cf4',a:'#ffd45c',c2:'#3c1c5c',c3:'#fcb43c',hat:'cap',hatc:'#fcb43c'},
 ivar:{skin:'#f4a884',hairc:'#c45c24',browc:'#8c3818',hair:'quiff',beard:'full',shape:'square',build:'broad',top:'vest',c1:'#e4642c',a:'#fff0c4',c2:'#1c3474',c3:'#5c1c3c'},
 noor:{skin:'#d4885c',hairc:'#2c1044',hair:'bun',shape:'bean',glasses:'round',top:'sweater',c1:'#d43c7c',a:'#ffd47c',c2:'#24348c',c3:'#fcc43c'},
 teo:{skin:'#5c3430',hairc:'#180c2c',hair:'afro',shape:'round',age:'child',top:'tee',c1:'#fcd43c',a:'#fc5c3c',c2:'#3c7ce4',c3:'#fc5c3c'}};
const S0:any={
 /** she crosses the town at sunset, a child skips the other way */
 mvwalk:({t,id}:any)=>{const li={to:[.8,-.5],sh:'#8c3cf0',hi:'#ffd06c'},gy=640;return <Full><LG id={id+'g'} c={['#5c1c94','#d43c7c','#fc8c3c','#fcc45c']}/><rect width={1280} height={720} fill={u(id+'g')}/><Halo id={id+'h'} t={t} x={960} y={420} r={420} c="#ffd86c" o={.7}/><circle cx={960} cy={430} r={74} fill="#fff0a4"/>
   <CityRow id={id+'c'} t={t} x={640} y={572} w={1500} c={['#5c1c78','#7c2884','#a43880','#d8587c']} lit={['#ffd06c','#ffb05c','#ffe49c']}/>
   <path d="M-10,556 H1290 V600 H-10Z" fill="#a43468"/><path d="M-10,596 H1290 V740 H-10Z" fill="#e4745c"/>{N(15).map(i=><path key={i} d={`M${i*96-30},598 L${i*96-60},740`} stroke="#a43468" strokeWidth={4}/>)}<path d="M-10,640 H1290" stroke="#a43468" strokeWidth={3} opacity={.7}/><path d="M-10,596 H1290" stroke="#ffc46c" strokeWidth={7}/>
   <WideTree id={id+'t1'} t={t} x={250} y={602} k={.95} c={['#fc7c6c','#c43c84','#8c2c8c','#642480','#441c70']} trunk="#3c1454"/><StreetLamp x={620} y={602} h={250} c="#3c1454" on="#ffe49c"/><StreetLamp x={1120} y={602} h={250} c="#3c1454" on="#ffe49c"/>
   <Moved name="run" t={t} speed={.72} x={1150} y={606} k={.62} yaw={-78} id={id+'k'} {...WHO.teo} feel="joy" light={{...li,to:[.8,-.5]}} shadow="#a42c5c"/>
   <Moved name="walk" t={t} x={110} y={gy+34} k={1.28} yaw={76} big={1.12} id={id+'a'} {...WHO.mira} feel="smile" light={li} shadow="#a42c5c" acts={[[2.1,{feel:'joy',look:[260,-300]}]]}/>
   <Air id={id+'p'} t={t} y={300} c={['#ffe49c','#fc7c5c']} n={26}/></Full>},
 /** he runs along the sea; the camera runs with him */
 mvrun:({t,id}:any)=>{const li={to:[-.6,-.8],sh:'#4c4cff',hi:'#fff0a4'},k=1.3,m=moveAt('run',t,{yaw:78,big:1.1}),L=lengthOf('run'),v=L.cycle[0]*(1+.1*.6)*Math.sin(78*Math.PI/180)/L.dur*k,cam=v*t,X=360,far=(q:number,w:number)=>((q%w)+w)%w,q={id:id+'a',t,...m.fig,...WHO.omar,feel:'joy',light:li,hat:'band',hatc:'#fcd43c'},gx=X-cam;
  return <Full><LG id={id+'g'} c={['#1c8ce4','#5cc4f4','#c4f0f4']}/><rect width={1280} height={720} fill={u(id+'g')}/><circle cx={250} cy={130} r={56} fill="#fff4b4"/><Halo id={id+'h'} t={t} x={250} y={130} r={260} c="#fff0a4" o={.6}/>
   <Strips id={id+'c'} t={-t} n={12} y={[60,300]} c={['#ffffff','#d4f4fc','#a4e0fc']} v={26} w={[90,360]} h={[12,26]}/>
   <clipPath id={id+'sc'}><rect x={-10} y={330} width={1300} height={170}/></clipPath><g clipPath={u(id+'sc')}><BandSea id={id+'s'} t={t*1.6} hor={()=>350} n={34} pal={['#1c84d4','#2c9ce4','#146cbc','#0c549c','#7ce4f4','#c4f8fc','#ffffff']}/></g>
   {(()=>{const x=far(900-cam*.12,1700)-200;return <g transform={`translate(${x},372) rotate(${3*Math.sin(t*1.4)})`}><path d="M-60,0 H64 L44,26 H-40Z" fill="#e43c5c"/><path d="M4,-6 V-120 L66,-14Z" fill="#fff4d4"/><path d="M-4,-6 V-100 L-46,-14Z" fill="#ffd45c"/></g>})()}
   <path d="M-10,486 H1290 V740 H-10Z" fill="#fcc45c"/><path d="M-10,486 H1290 V500 H-10Z" fill="#fff4d4"/>
   {N(7).map(i=>{const x=far(i*300-cam*.55,2100)-300;return <g key={i} transform={`translate(${x},560)`}>{i%2?<><path d="M-4,0 L10,-190 L16,0Z" fill="#a4442c"/>{N(6).map(j=><path key={j} d={crv([[8,-188,1],[8+80*Math.cos(j*1.05+.3)*.6,-206-46*Math.abs(Math.sin(j*1.05))],[8+104*Math.cos(j*1.05+.3),-164-20*Math.sin(j*1.05)+4*Math.sin(t*3+j)]])} fill={j%2?'#1c8c6c':'#14a474'} stroke="#1c8c6c" strokeWidth={10} strokeLinejoin="round"/>)}</>:<><path d="M-4,0 V-130" stroke="#fff4d4" strokeWidth={8}/><path d="M-90,-110 Q0,-210 90,-110Z" fill="#f43c64"/><path d="M-30,-110 Q0,-200 30,-110Z" fill="#fff4d4"/></>}</g>})}
   <path d="M-10,590 H1290 V740 H-10Z" fill="#e4944c"/>{N(26).map(i=>{const x=far(i*62+R('st'+i)*40-cam,1612)-160;return <ellipse key={i} cx={x} cy={604+R('sy'+i)*110} rx={12+R('sr'+i)*18} ry={5} fill={i%3?'#c46c3c':'#ffdc84'}/>})}
   {N(9).flatMap(n=>feetOf('run').filter(f=>f.from>=0&&f.from<L.dur).map((f,j)=>{const a=n*L.dur+f.from,dt=t-a;if(dt<0||dt>.55)return null;const px=gx+k*(f.at[0]+n*L.cycle[0])*1.06*Math.sin(78*Math.PI/180);return <g key={n+'_'+j}>{N(6).map(i=><circle key={i} cx={px-20-dt*(40+60*R('dx'+i))-i*3} cy={648-dt*(70+90*R('dy'+i))+dt*dt*260} r={(8+7*R('dr'+i))*(1-dt/.55)} fill="#ffdc84"/>)}</g>}))}
   <g transform={`translate(${gx+m.x*k},650) scale(${k})`}><Ground p={q} c="#a44c3c" o={.6}/><Figure {...q}/></g>
   {N(5).map(i=>{const x=far(R('v'+i)*1400-t*1500,1500)-100;return <path key={i} d={`M${x},${200+i*76} h${90+40*i}`} stroke="#fff" strokeWidth={4} strokeLinecap="round" opacity={.35}/>})}</Full>},
 /** up the lighthouse with a lantern */
 mvstairs:({t,id}:any)=>{const k=1.12,yaw=80,sy=Math.sin(yaw*Math.PI/180),m=moveAt('stairsup',t,{yaw}),L=lengthOf('stairsup'),F=feetOf('stairsup').filter(f=>f.from>-1).slice(0,2),A=F[0].at,run=L.cycle[0]/2*sy*k,up=L.cycle[2]/2*k,x0=250,y0=640,base:P2=[x0+A[0]*sy*k,y0-A[1]*k],kk=t/L.dur*2,cx=-kk*run*.62,cy=kk*up*.72,st=(i:number):P2=>[base[0]+i*run,base[1]-i*up],
   q:any={id:id+'a',t,...m.fig,...WHO.lin,feel:'doubt',look:[260,-260],light:{to:[.75,-.2],sh:'#5c34f4',hi:'#ffd45c',k:.72,l:.3},hands:{l:'open',r:'hold'},reach:{r:[104,-172+(m.fig.body.bodyy+126)+4*Math.sin(t*5.6),30]},grip:{r:1}};q.body={...q.body,handron:1,headq:(q.body.headq||0)-14};const gp=gripAt(q,'r'),sw=9*Math.sin(t*5.6+.6);
  return <Full><rect width={1280} height={720} fill="#1c1454"/><g transform={`translate(${cx*.5},${cy*.5})`}><g transform="translate(-120,-420) scale(1.15)"><PaveWall id={id+'w'} s={150} c={['#17104a','#241a66','#2c2276','#352a88']}/></g><g transform="translate(-120,300) scale(1.15)"><PaveWall id={id+'w2'} s={150} c={['#17104a','#241a66','#2c2276','#352a88']}/></g>
    {[[620,40],[1180,-250]].map(([x,y],i)=><g key={i} transform={`translate(${x},${y})`}><path d="M-60,120 V-10 A60,60 0 0 1 60,-10 V120Z" fill="#100c40"/><path d="M-46,112 V-8 A46,46 0 0 1 46,-8 V112Z" fill="#2c5cc4"/><path d="M-46,70 Q0,40 46,76 V112 H-46Z" fill="#1c3c94"/><circle cx={14} cy={8} r={15} fill="#fff4c4"/><path d="M0,-52 V112 M-46,34 H46" stroke="#100c40" strokeWidth={7}/><g transform="translate(0,40) rotate(208)" opacity={.35}><RayBeam id={id+'rb'+i} t={t} L={620} w={24} c="#5c8cf4"/></g></g>)}</g>
   <g transform={`translate(${cx},${cy})`}><Halo id={id+'h'} t={t} x={x0+m.x*k+gp[0]*k} y={y0+m.y*k+gp[1]*k+30} r={330} c="#ffb43c" o={.6}/>
    {N(26).map(i=>{const [x,y]=st(i-5);return <g key={i}><path d={poly([[x-run*.66,y],[x+run*.4,y],[x+run*.4,y+900],[x-run*.66,y+900]])} fill="#5c3ca4"/><path d={poly([[x-run*.66,y],[x+run*.4,y],[x+run*.4,y+15],[x-run*.66,y+15]])} fill="#c46cb4"/><path d={poly([[x-run*.66,y+15],[x+run*.4,y+15],[x+run*.4,y+up],[x-run*.66,y+up]])} fill={i%2?'#4c3094':'#442a8c'}/></g>})}
    <g transform={at(m,x0,y0,k)}><Figure {...q}/><g transform={`translate(${gp[0]},${gp[1]}) rotate(${sw})`}><path d="M0,-4 V16" stroke="#2c1048" strokeWidth={5}/><path d="M-19,20 H19 L15,62 H-15Z" fill="#ffdc6c"/><path d="M-22,14 H22 V23 H-22Z M-18,60 H18 V69 H-18Z" fill="#a43c4c"/><path d={crv([[0,28],[8,44],[0,57],[-8,44]])} fill="#fff8dc"/></g><Figure {...q} layer="fingers"/></g></g>
   <Corner id={id+'c'} x={560} y={330} r={820} c="#0c0834" o={.75}/></Full>},
 /** up the ladder to the apples */
 mvladder:({t,id}:any)=>{const k=1.16,yaw=80,sy=Math.sin(yaw*Math.PI/180),L=lengthOf('ladder'),m=moveAt('ladder',t,{yaw,phase:.02,lean:-8}),x0=470,y0=610,A=feetOf('ladder').filter(f=>f.s==='r')[0].at,sl=L.cycle[0]*sy/L.cycle[2],rung=L.cycle[2]/2,pt=(h:number):P2=>[x0+k*(A[0]*sy+6+h*sl),y0-k*(h-2)],cam=ease(t/5)*120,q:any={id:id+'a',t,...m.fig,...WHO.bo,hat:'band',feel:'joy',look:[210,-420],light:{to:[-.5,-.85],sh:'#7c3cf0',hi:'#fff09c'}},H0=-2.6*rung,H1=11.4*rung,off=(p:P2,d:number)=>[p[0]+d,p[1]+d*.12];
  const rail=(d:number,c:string)=><path d={poly([off(pt(H0),d-8),off(pt(H1),d-8),off(pt(H1),d+8),off(pt(H0),d+8)])} fill={c}/>;
  return <Full><LG id={id+'g'} c={['#3cb4f4','#a4e4e4','#fff0b4']}/><rect width={1280} height={720} fill={u(id+'g')}/><g transform={`translate(0,${cam})`}><Bank id={id+'b'} y={(x:number)=>540-40*Math.sin(x/210)} c="#5cc47c" edge="#c4f08c" n={15}/><path d={crv([[-60,640],[300,590],[700,630],[1340,600],[1340,980],[-60,980]])} fill="#2c9c74"/>
    <WideTree id={id+'t'} t={t*.5} x={930} y={700} k={2.35}/>
    {N(13).map(i=><g key={i} transform={`translate(${1000+Math.cos(i*2.4)*200*Math.sqrt((i+.5)/13)},${175+Math.sin(i*2.4)*110*Math.sqrt((i+.5)/13)}) rotate(${5*Math.sin(t*1.7+i)})`}><path d="M0,-30 V-14" stroke="#4c1c3c" strokeWidth={4}/><circle r={17} fill="#f43c4c"/><path d="M-4,17 A17,17 0 0 0 16,-6 A20,20 0 0 1 -4,17Z" fill="#a41c5c"/><circle cx={-6} cy={-6} r={4} fill="#ffc4a4"/></g>)}
    {rail(17,'#a4542c')}{N(15).map(i=>{const p=pt((i-3)*rung);return <g key={i}><path d={`M${p[0]-22},${p[1]-1} L${p[0]+22},${p[1]+4}`} stroke="#8c4424" strokeWidth={11} strokeLinecap="round"/></g>})}
    <g transform={at(m,x0,y0,k)}><Figure {...q}/></g>
    {rail(-19,'#e4a04c')}
    <g transform={at(m,x0,y0,k)}><Figure {...q} layer="fingers"/></g>
    {N(26).map(i=>{const x=R('gx'+i)*1400-60,s=.6+R('gs'+i);return <path key={i} d={`M${x},740 q${6*Math.sin(t*2+i)},${-40*s} ${10*Math.sin(t*2+i)+6},${-70*s} q4,${40*s} 14,${70*s}Z`} fill={i%2?'#1c7c64':'#147058'}/>})}</g></Full>},
 /** a heavy crate is lifted and carried off, one recording from the first bend to the last step */
 mvlift:({t,id}:any)=>{const k=1.36,yaw=76,t1=Math.min(t*1.02,4.1),x0=560,y0=650,GR=.86,li={to:[-.75,-.6],sh:'#7c34f0',hi:'#ffe49c'},mk=(tt:number)=>{const m=moveAt('lift',tt,{yaw}),q:any={id:id+'a',t:tt,...m.fig,...WHO.ivar,feel:tt<.7||tt>2.1?'calm':'effort',strain:tt>GR?.5:.1,light:li};return {m,q}},mid=(tt:number)=>{const {m,q}=mk(tt),a=gripAt(q,'l'),b=gripAt(q,'r');return [x0+k*(m.x+(a[0]+b[0])/2),y0+k*(m.y+(a[1]+b[1])/2)]},{m,q}=mk(t1),g=mid(Math.max(GR,t1)),g0=mid(GR),W=150,Hh=104,rest=y0+6-Hh/2,kk=ease((t1-GR)/.35),cx=g[0]+lp(26,0,ease((t1-1.2)/.6)),cy=t1<GR?rest:Math.min(rest,lp(rest,g[1]-6,kk)),rot=t1<GR?0:-7*Math.sin(cl((t1-GR)/.8)*Math.PI),back=t1>1.75&&t1<2.05;
  const crate=<g transform={`translate(${cx},${cy}) rotate(${rot})`}><path d={poly([[-W/2,-Hh/2],[W/2,-Hh/2],[W/2,Hh/2],[-W/2,Hh/2]])} fill="#e49c3c"/><path d={poly([[W*.2,-Hh/2],[W/2,-Hh/2],[W/2,Hh/2],[W*.06,Hh/2]])} fill="#b45c3c"/>{[-1,0,1].map(i=><path key={i} d={`M${-W/2},${i*30-15} H${W/2}`} stroke="#8c3c34" strokeWidth={4}/>)}<path d={`M${-W/2},${-Hh/2} h20 V${Hh/2} h-20Z M${W/2-20},${-Hh/2} h20 V${Hh/2} h-20Z`} fill="#c4743c"/><path d={`M${-W/2},${-Hh/2} H${W/2} v9 H${-W/2}Z`} fill="#ffd47c"/><path d={crv([[-14,6],[0,-20],[14,6],[0,20]])} fill="#f43c4c"/></g>;
  return <Full><LG id={id+'g'} c={['#24206c','#4c2c94','#a43c8c']}/><rect width={1280} height={720} fill={u(id+'g')}/>
   {[60,330].map((y,r)=><g key={r}>{N(6).map(i=>i===2&&r?null:<Block key={i} x={-30+i*232+(r?30:0)} y={y+190} w={176+30*R('bw'+i+r)} h={90+70*R('bh'+i+r)} c={['#6c34a4','#8c3c94','#4c3ca4'][(i+r)%3]}/>)}<rect x={-10} y={y+188} width={1300} height={16} fill="#1c1454"/></g>)}{[180,640,1100].map(x=><rect key={x} x={x} y={0} width={18} height={600} fill="#1c1454"/>)}
   <path d="M-10,574 H1290 V740 H-10Z" fill="#5c2c84"/><path d={poly([[-10,574],[420,574],[820,740],[-10,740]])} fill="#c4608c" opacity={.55}/><path d={poly([[-20,120],[40,90],[640,740],[-20,740]])} fill="#ffd48c" opacity={.13}/>
   <Block x={930} y={690} w={210} h={150} c="#c4543c"/><FruitCrate id={id+'f'} x={1036} y={528} k={1.45}/><FruitCrate id={id+'f2'} x={170} y={668} k={1.5} c="#fcc43c"/>
   <ellipse cx={cx} cy={y0+10} rx={90} ry={11} fill="#2c1054" opacity={.55*cl(1-(rest-cy)/260)}/>
   <g transform={at(m,x0,y0,k)}><Ground p={q} c="#2c1054" o={.55}/></g>
   {t1<GR-.02?<>{crate}<g transform={at(m,x0,y0,k)}><Figure {...q}/></g></>:back?<>{crate}<g transform={at(m,x0,y0,k)}><Figure {...q}/></g></>:<><g transform={at(m,x0,y0,k)}><Figure {...q}/></g>{crate}<g transform={at(m,x0,y0,k)}><Figure {...q} layer="fingers"/></g></>}
   <Air id={id+'p'} t={t} x={260} y={380} w={360} h={260} c={['#ffe49c','#fc9c7c']} n={30}/><Corner id={id+'c'} x={520} y={380} r={860} c="#140a40" o={.6}/></Full>},
 /** one small man against a stone; the hands stay on it, the feet dig in */
 mvpush:({t,id}:any)=>{const k=1.22,yaw=80,o={yaw,lean:-20,speed:1.05},m=moveAt('push',t,o),x0=150,y0=640,li={to:[.7,-.7],sh:'#5c3cff',hi:'#fff0b4'},L=lengthOf('push'),v=L.cycle[0]*Math.sin(yaw*Math.PI/180)/L.dur*1.05,sx=v*t+.25*(m.x-v*t),fx=(X:number,Y:number,z=0)=>[(X-x0)/k-m.x,(Y-y0)/k-m.y,z],SX=x0+k*(sx+158),rot=sx/2.05/1.9*.9;
  const q:any={id:id+'a',t,...m.fig,...WHO.omar,hair:'bald',beard:'goatee',c1:'#24a4a4',feel:'effort',strain:1,light:li,hands:{l:'flat',r:'flat'},wrist:{l:-58,r:-58},reach:{l:fx(SX+6,470,22),r:fx(SX+14,424,-20)}};q.body={...q.body,handlon:1,handron:1};
  return <Full><LG id={id+'g'} c={['#fc6c4c','#fcac5c','#ffe49c']}/><rect width={1280} height={720} fill={u(id+'g')}/><circle cx={980} cy={210} r={92} fill="#fff4c4"/><Halo id={id+'h'} t={t} x={980} y={210} r={420} c="#fff0a4" o={.6}/>
   <Mesa id={id+'m1'} x={250} y={570} w={420} h={290} c={['#f0785c','#c4406c','#8c2c74','#e4645c']}/><Mesa id={id+'m2'} x={1130} y={570} w={330} h={190} c={['#f48c64','#d4506c','#9c3478','#e4645c']}/>
   <path d={crv([[-60,560],[300,530],[700,556],[1340,524],[1340,800],[-60,800]])} fill="#f49c4c"/><path d={crv([[-60,650],[500,634],[1340,648],[1340,820],[-60,820]])} fill="#e4744c"/>
   <path d={`M-20,664 Q${SX*.5},656 ${SX},662`} stroke="#b44454" strokeWidth={16} fill="none" strokeLinecap="round"/>
   {N(14).map(i=><path key={i} d={crv([[R('rx'+i)*1300,690+R('ry'+i)*34],[R('rx'+i)*1300+26,680+R('ry'+i)*34],[R('rx'+i)*1300+44,692+R('ry'+i)*34]])} fill={i%2?'#b44454':'#ffb46c'}/>)}
   <ellipse cx={SX+170} cy={656} rx={210} ry={18} fill="#7c2054" opacity={.6}/>
   <g transform={`translate(${SX+172},${488-2*Math.abs(Math.sin(t*4))})`}><clipPath id={id+'s'}><path d={crv([[-168,60],[-166,-70],[-110,-160],[10,-186],[120,-150],[176,-50],[170,80],[110,160],[-90,164]])}/></clipPath><path d={crv([[-168,60],[-166,-70],[-110,-160],[10,-186],[120,-150],[176,-50],[170,80],[110,160],[-90,164]])} fill="#8c5cc4"/><g clipPath={u(id+'s')}><path d={crv([[-168,170],[-168,-70],[-110,-160],[-90,-60],[-40,40],[-20,170]])} fill="#5434a4"/><path d={crv([[-20,-190],[120,-150],[180,-50],[120,-60],[60,-110]])} fill="#fcb48c"/><path d="M-60,-120 L-30,-60 L-56,-10 L-20,50 M60,-60 L40,0 L76,60" stroke="#3c2084" strokeWidth={8} fill="none" strokeLinejoin="round"/>{[[70,40,22],[-110,100,16],[110,100,14]].map(([x,y,r],i)=><circle key={i} cx={x} cy={y} r={r} fill="#6c44b4"/>)}</g></g>
   <g transform={at(m,x0,y0,k)}><Ground p={q} c="#7c2054" o={.6}/><Figure {...q}/></g>
   {N(16).map(i=>{const T=.7,a=(t+R('t'+i)*T)/T,f=a%1,n=Math.floor(a);return <circle key={i} cx={SX+20-60*f*R('q'+i+n)-10} cy={652-50*f*R('w'+i+n)+40*f*f} r={9*(1-f)*(.4+R('r'+i))} fill="#ffcc84" opacity={.9}/>})}
   {[1.1,2.3,3.4].map((a,i)=>{const d=t-a;return d>0&&d<.8?<path key={i} d={crv([[0,-9],[6,3],[0,9],[-6,3]])} transform={`translate(${x0+k*(m.x+110)-70*d},${290-110*d+230*d*d}) scale(1.5)`} fill="#c4ecff"/>:null})}</Full>},
 /** among piles of books, chin in the hands, until the idea comes */
 mvthink:({t,id}:any)=>{const k=1.75,x0=560,y0=640,id2=t>3.1,li={to:[.7,-.45],sh:'#5c34f0',hi:'#ffd06c',k:.7,l:.28},m=moveAt('think',t,{yaw:52,from:.5,to:4.0,speed:.95}),q:any={id:id+'a',t,...m.fig,...WHO.noor,feel:'doubt',look:[60,-330],light:li,acts:[[1.5,{look:[190,-190]}],[3.1,{feel:'surprise',look:[150,-380],adj:{headq:-12}}],[3.6,{feel:'joy'}]]};
  const pile=(x:number,y:number,n:number,s:string,w=150)=>N(n).map(i=>{const c=['#e43c5c','#2c7cd4','#fcb43c','#24a484','#8c44c4','#f47c34'][Math.floor(R(s+i)*6)],ww=w*(.8+.3*R(s+'w'+i)),dx=(R(s+'d'+i)-.5)*26,h=22;return <g key={s+i} transform={`translate(${x+dx},${y-i*h})`}><path d={poly([[-ww/2,0],[ww/2,0],[ww/2,-h+2],[-ww/2,-h+2]])} fill={c}/><path d={poly([[ww*.1,0],[ww/2,0],[ww/2,-h+2],[ww*.22,-h+2]])} fill={mul(c,'#5c34f0',.6)}/><path d={`M${-ww*.38},${-h+2} v${h-2} M${-ww*.3},${-h+2} v${h-2}`} stroke="#ffe49c" strokeWidth={3}/></g>});
  return <Full><rect width={1280} height={720} fill="#2c1860"/><path d="M-10,600 H1290 V740 H-10Z" fill="#4c1c5c"/>
   {N(3).map(r=><g key={r}>{N(34).map(i=>{const h=88+R('h'+r+i)*50,x=i*39-20,skip=x>770&&x<1100;return skip?null:<rect key={i} x={x} y={70+r*178+138-h} width={34} height={h} rx={3} fill={['#4c2c94','#6c2c84','#3c3ca4','#84346c','#5c2478'][Math.floor(R('c'+r+i)*5)]}/>})}<rect x={-10} y={208+r*178} width={1300} height={16} fill="#1c0c40"/></g>)}
   <path d="M790,560 V170 A150,150 0 0 1 1090,170 V560Z" fill="#1c0c40"/><path d="M806,560 V172 A134,134 0 0 1 1074,172 V560Z" fill="#1c4cac"/><circle cx={990} cy={170} r={44} fill="#fff4c4"/>{N(14).map(i=><circle key={i} cx={820+R('s'+i)*240} cy={90+R('t'+i)*300} r={1.6+2*R('u'+i)} fill="#c4e0ff" opacity={.5+.5*Math.sin(t*3+i)}/>)}<path d="M806,460 l50,-60 40,30 60,-80 50,70 68,-40 V560 H806Z" fill="#14307c"/><path d="M940,40 V560 M806,300 H1074" stroke="#1c0c40" strokeWidth={10}/>
   <Halo id={id+'h'} t={t} x={860} y={420} r={400} c="#ff9c3c" o={.65}/>
   {pile(200,690,9,'p1',190)}<PaperPile id={id+'pp'} x={1130} y={704} w={210} h={400} lit={.75} c={['#fcd4a4','#c46c9c','#fff0d4','#8c4494']}/>{pile(330,700,4,'p4',160)}{pile(862,690,8,'p5',150)}
   <g transform="translate(862,512)"><path d="M-34,0 H34 L26,-12 H-26Z" fill="#c4743c"/><path d="M-13,-12 h26 v-52 h-26Z" fill="#fff0c4"/><path d={crv([[0,-100-4*Math.sin(t*9)],[9,-78],[0,-64],[-9,-78]])} fill="#ffd43c"/><path d={crv([[0,-86],[5,-75],[0,-66],[-5,-75]])} fill="#fff8dc"/></g>
   <ellipse cx={x0+10} cy={y0+14} rx={150} ry={15} fill="#1c0c40" opacity={.6}/>{pile(x0-34,y0+14,5,'p3',170)}
   <g transform={at(m,x0,y0,k)}><Figure {...q}/></g>
   {id2&&<g transform={`translate(${x0+190},${124-10*ease((t-3.1)/.4)}) scale(${ease((t-3.1)/.25)*(1+.05*Math.sin(t*9))})`}><Halo id={id+'b'} t={t} x={0} y={0} r={130} c="#ffe45c" o={.9}/><path d={crv([[0,-44],[36,-26],[34,10],[16,34],[-16,34],[-34,10],[-36,-26]])} fill="#ffe45c"/><path d="M-15,38 H15 V54 H-15Z" fill="#8c5cc4"/><path d="M-10,30 L-6,0 L0,10 L6,0 L10,30" stroke="#f4843c" strokeWidth={4} fill="none"/></g>}
   <Corner id={id+'c'} x={700} y={420} r={800} c="#0c0434" o={.7}/></Full>},
 /** the chest opens by itself: he starts, jumps and runs */
 mvscare:({t,id}:any)=>{const k=1.25,x0=700,y0=650,op=ease((t-.1)/.35)*(1+.04*Math.sin(t*14)),li={to:[.9,-.05],sh:'#5c1cf4',hi:'#9cff5c',k:.78,l:.2+.2*op,rim:4*op,rimc:'#b4ff6c'},cx=960;
  return <Full><rect width={1280} height={720} fill="#1c1048"/>{N(12).map(i=><rect key={i} x={i*112-20} y={0} width={104} height={560} fill={i%2?'#241658':'#2a1a64'}/>)}<path d="M-10,556 H1290 V740 H-10Z" fill="#341c5c"/>{N(5).map(i=><path key={i} d={`M-10,${572+i*i*9+i*10} H1290`} stroke="#1c1048" strokeWidth={4}/>)}<path d={poly([[cx-60,600],[cx+90,600],[500,-20],[200,-20],[-10,300]])} fill="#9cff5c" opacity={.13*op}/>
   <Halo id={id+'h'} t={t} x={cx} y={560} r={520} c="#8cff4c" o={.62*op}/>
   {[[90,150,120],[330,190,90]].map(([x,y,w],i)=><g key={i} transform={`rotate(${op*(i?-5:4)} ${x} ${y})`}><rect x={x} y={y} width={w} height={w*1.25} fill="#8c4c34"/><rect x={x+10} y={y+10} width={w-20} height={w*1.25-20} fill="#3c5c8c"/><circle cx={x+w/2} cy={y+w*.55} r={w*.2} fill="#c4946c"/><path d={`M${x+w*.2},${y+w*1.25-10} Q${x+w/2},${y+w*.6} ${x+w*.8},${y+w*1.25-10}Z`} fill="#5c2c5c"/></g>)}
   <g transform={`translate(${cx},660)`}><path d="M-120,-96 H120 V-10 H-120Z" fill="#0c0628"/><g opacity={op}>{[-34,30].map((x,i)=><g key={i}><path d={crv([[x-22,-120-34*op],[x,-140-34*op],[x+22,-122-34*op],[x,-106-34*op]])} fill="#e4ff5c"/><circle cx={x-7} cy={-122-34*op} r={8} fill="#1c0834"/></g>)}{[-92,-64,66,92].map((x,i)=><SwampArm key={i} id={id+'sa'+i} t={t+i} x={x} y={-84} h={(150+40*(i%2))*op+1} w={30} dir={i<2?-1:1}/>)}</g>
    <g transform={`translate(112,-92) rotate(${64*op})`}><path d="M-236,0 V-34 Q-118,-84 4,-34 V0Z" fill="#a4482c"/><path d="M-236,-10 H4 V4 H-236Z" fill="#fcb43c"/></g>
    <path d="M-124,-92 H124 L114,0 H-114Z" fill="#8c3424"/><path d="M20,-92 H124 L114,0 H40Z" fill="#5c1c3c"/><path d="M-124,-92 H124 V-78 H-124Z" fill="#fcb43c"/><path d="M-70,-92 h18 V0 h-14Z M52,-92 h18 L66,0 h-14Z" fill="#e4943c"/></g>
   <Moved name="recoil" t={t} speed={1.0} start={.25} x={x0} y={y0} k={k} yaw={80} big={1.08} id={id+'a'} {...WHO.sami} age="adult" feel="calm" light={li} shadow="#140830" acts={[[.35,{feel:'surprise',look:[200,-60]}],[1.25,{feel:'fear'}]]}/>
   <Air id={id+'p'} t={t} x={cx-60} y={430} w={260} h={240} c={['#d4ff7c','#5cff8c']} n={34} v={[-30,-46]}/><Corner id={id+'c'} x={760} y={430} r={840} c="#0c0430" o={.7}/></Full>},
};
/* ---------- objects.tsx reads these ---------- */
export const moved:any={...S0};
export const movedColors:any={mvwalk:'#fc8c3c',mvrun:'#1c8ce4',mvstairs:'#5c3ca4',mvladder:'#2c9c74',mvlift:'#a43c8c',mvpush:'#fcac5c',mvthink:'#2c1860',mvscare:'#8cff4c'};
