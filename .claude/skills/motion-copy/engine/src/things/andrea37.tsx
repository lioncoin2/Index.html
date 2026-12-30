import React from 'react';
import {Full,go,mix} from './kit';
import {Boss,BossHead,NameTag,Officer,OfficerHead,STRIDE,handOf} from './andreacast';
import {Soul,clapAt} from './andrea14';
import {Field,Disc} from './calm';
import {tubeOf} from './bodies';
/** THE BORROWED NAME, part 37, first two minutes in the order of the audio, calm places: tw_arrive, tw_caught, tw_clap.
 * tw_arrive cues [start, "Andrea", "clinic", "But this morning"]; tw_caught [start, "struggle", "ask", "you know"]; tw_clap [start, second sentence, "flies", "thank"] */
const S=Math.sin,f1=(v:number)=>String(Math.round(v*10)/10),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),lp=(a:number,b:number,k:number)=>a+(b-a)*k,ez=(k:number)=>k*k*(3-2*k),RD={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const};
const el=(x:number,y:number,a:number,b=a)=>`M${f1(x-a)},${f1(y)}a${f1(a)},${f1(b)} 0 1 1 ${f1(2*a)},0a${f1(a)},${f1(b)} 0 1 1 ${f1(-2*a)},0Z`,bx=(x:number,y:number,w:number,h:number,r=8)=>`M${f1(x+r)},${f1(y)}h${f1(w-2*r)}q${r},0 ${r},${r}v${f1(h-2*r)}q0,${r} ${-r},${r}h${f1(-(w-2*r))}q${-r},0 ${-r},${-r}v${f1(-(h-2*r))}q0,${-r} ${r},${-r}Z`;
const Zoom=({at,children}:any)=><g transform={`translate(640,360) scale(${at[2].toFixed(4)}) translate(${f1(-at[0])},${f1(-at[1])})`}>{children}</g>;
const Shadow=({x,y,a,c,o=.45}:any)=><path d={el(x,y,a,a*.13)} fill={c} opacity={o}/>;
/** small rounded white car, side view, nose to the right; 0,0 = ground under its middle, 440 wide, 230 high */
const Car=({x,y,s=1}:any)=><g transform={`translate(${x},${y}) scale(${s})`}><Shadow x={0} y={0} a={235} c="#4c0c3c"/>
 <path d="M-214,-58C-222,-108 -198,-128 -156,-134C-132,-206 -98,-232 -20,-232C62,-232 104,-200 134,-138C196,-130 222,-108 220,-70Q220,-42 190,-42H-188Q-212,-42 -214,-58Z" fill="#fff8f4"/>
 <path d="M-214,-86C-90,-72 90,-72 221,-86Q222,-42 190,-42H-188Q-216,-42 -214,-86Z" fill="#d8ccf8"/>
 <path d="M-128,-140C-110,-192 -86,-210 -30,-210H-20V-140ZM4,-210C56,-208 82,-188 104,-140H4Z" fill="#2c5cb4"/><path d="M-100,-152L-70,-198H-48L-86,-146ZM30,-148L52,-202H66L48,-146Z" fill="#8cd4ff"/>
 <path d="M-30,-118H4" {...RD} stroke="#8c7cd0" strokeWidth={9}/><path d={el(204,-98,13,16)} fill="#ffd44c"/><path d={el(-206,-100,9,14)} fill="#ff4c6c"/>
 {[-128,128].map(a=><g key={a}><path d={el(a,-44,52)} fill="#2c1458"/><path d={el(a,-44,24)} fill="#f4ecff"/></g>)}</g>;
/** one large house without windows; 0,0 = middle of its foot */
const Mass=({x,y,w,h,c,d}:any)=><g transform={`translate(${x},${y})`}><path d={`M${-w/2},40V${-h}H${w/2}V40Z`} fill={c}/><path d={`M${-w/2-22},${-h+6}Q${-w/2-22},${-h-26} ${-w/2+14},${-h-30}L0,${-h-92}L${w/2-14},${-h-30}Q${w/2+22},${-h-26} ${w/2+22},${-h+6}Z`} fill={d}/></g>;
const DOOR='M-116,0V-312A116,116 0 0 1 116,-312V0Z';
/** the clinic; 0,0 = middle of the door's foot */
const Clinic=({x,y}:any)=><g transform={`translate(${x},${y})`}>
 <path d="M-300,-540C-300,-700 -170,-716 0,-716C170,-716 300,-700 300,-540Z" fill="#0c6c7c"/><path d="M-280,-545H280V20H-280Z" fill="#14a8a0"/><path d="M150,-545H280V20H150Z" fill="#0c8490"/><path d="M-310,-556Q0,-530 310,-556V-526Q0,-496 -310,-526Z" fill="#fff0e0"/>
 <circle cy={-500} r={60} fill="#fff8f0"/><path d="M-14,-542H14V-514H42V-486H14V-458H-14V-486H-42V-514H-14Z" fill="#f02c4c"/>
 <path d="M-138,0V-312A138,138 0 0 1 138,-312V0Z" fill="#fff0e0"/><path d={DOOR} fill="#ffe27a"/><path d="M-116,-64H116V0H-116Z" fill="#ffc050"/><path d="M-94,-300L-48,-364V-160L-94,-92ZM34,-270L66,-310V-130L34,-76Z" fill="#fffbe0" opacity={.5}/><path d="M0,-428V0" stroke="#fff0e0" strokeWidth={12}/><path d="M-26,-190V-132M26,-190V-132" {...RD} stroke="#14a8ac" strokeWidth={14}/><path d="M-176,0H176Q204,0 204,24H-204Q-204,0 -176,0Z" fill="#fff0e0"/></g>;
/** the boss walking with his name on the chest; grip 0..1 = his hand takes the card to set it right, w = tag width in figure numbers */
const Named=({id,t,x,y,s,walk,g,look,lid,grip=0,tilt=0,w=132,drop=0}:any)=>{const arms:any=['down','card',grip],b=handOf('boss','card',undefined,{walk,go:g,t,id}),b0=handOf('boss','card',undefined,{t:0,id}),h=handOf('boss',arms,'near',{walk,go:g,t,id}),
 tx=16+(grip>0?0:b[0]-b0[0]),ty=-404+drop+(grip>0?0:b[1]-b0[1]),sw=tilt+2.4*S(walk*2*Math.PI-.8)*g+1.2*S(t*1.6)*(1-g)*(1-grip),held=grip>.92;
 return <><Shadow x={x+8} y={y+2} a={130*s} c="#3c0c4c"/><Boss id={id} t={t} x={x} y={y} s={s} walk={walk} go={g} look={look} lid={lid} cold={1} arms={arms} held={held?<NameTag x={f1(tx-h[0])} y={f1(ty-h[1])} w={w} swing={sw}/>:undefined}/>{!held&&<NameTag x={f1(x+tx*s)} y={f1(y+ty*s)} w={w*s} swing={sw}/>}</>};

/* -------------------------------------------------------------- tw_arrive */
const arrive=({l,t,id}:any)=>{const [,c1=6.33,c2=8.35,c3=11.43]=l?.cues||[],dur=l?.dur||15,q1=c2-.45,q2=c3-.3;
 const Sky=<Field id={id} c={['#b01c3c','#d43c30','#e86434']}/>;
 if(t<q1){const s=.84,st=STRIDE.boss*s,stop=c1-.05,a=.7,X0=590,V=390/(stop-a/2),dist=(q:number)=>q<=0?0:q<stop-a?q*V:q<stop?(stop-a)*V+V*a/2-V*(stop-q)**2/(2*a):(stop-a/2)*V,d=dist(t),x=X0+d,walk=.2+d/st,g=cl((stop-t)/a),
  /* half way he looks back at the car he left */back=go(t,c1*.42,.4)*(1-go(t,c1*.42+1.1,.4)),
  dn=go(t,c1-.05,.35)*(1-go(t,c1+1,.4)),grip=go(t,c1+.08,.4)*(1-go(t,c1+1.05,.35)),set=go(t,c1+.5,.5),k=go(t,.3,c1+.2),pop=1+.6*go(t,c1-.35,.4),cam=[lp(600,925,k),lp(372,366,k),lp(1,1.04,go(t,c1-.4,1.3))];
  return <Full>{Sky}<Zoom at={cam}><Disc x={900} y={330} r={180} c="#ffc444" h="#ffe08c" o={.24}/>
   <Mass x={160} y={540} w={330} h={240} c="#b83050" d="#982448"/><Mass x={640} y={540} w={280} h={150} c="#c43c4c" d="#a42c48"/><Mass x={1370} y={540} w={360} h={280} c="#b83050" d="#982448"/>
   <path d="M-400,528H1900V1000H-400Z" fill="#a42448"/><path d="M-400,612H1900V1000H-400Z" fill="#841844"/>
   <Car x={340} y={652}/>
   <Named id={id+'b'} t={t} x={x} y={682} s={s} walk={walk} g={g} look={[lp(lp(.7,-1,back),.35,dn),lp(0,1,dn)]} lid={lp(.12,.34,dn)} grip={grip} tilt={15*(1-set)} w={134*pop} drop={3*go(t,c1-.1,.4)}/>
  </Zoom></Full>}
 /* clinic: far and near are one place */
 const s=.73,st=STRIDE.boss*s,X2=(q:number)=>{const u=q-q1,A=2.6,v1=185,v2=58,T=.6;return 0+(u<A?v1*u:u<A+T?v1*A+v1*(u-A)-(v1-v2)*(u-A)**2/(2*T):v1*A+(v1+v2)*T/2+v2*(u-A-T))},x=X2(t),walk=x/st,
  place=<><Mass x={-40} y={580} w={340} h={260} c="#b83050" d="#982448"/><Mass x={1420} y={580} w={360} h={300} c="#b83050" d="#982448"/><path d="M-1400,570H2700V1400H-1400Z" fill="#a42448"/><path d="M-1400,660H2700V1400H-1400Z" fill="#841844"/><Clinic x={880} y={640}/></>;
 if(t<q2)return <Full>{Sky}<Zoom at={[640,360,1+.025*go(t,q1,2.8)]}><Disc x={260} y={220} r={110} c="#ffc444" h="#ffe08c" o={.24}/>{place}
   <Named id={id+'b'} t={t} x={x} y={664} s={s} walk={walk} g={1} look={[.8,-.1]} lid={.14}/></Zoom></Full>;
 /* behind the garden wall */
 const k=.56,a=go(t,q2,dur-q2-.3),E=528,up=(i:number)=>go(t,c3+[0,.35,.7][i],.55),lk:any=[lp(.5,1,go(t,c3+1,2)),-.55],sh=go(t,c3+1.35,.4),
  Peek=({i,who,X,sc}:any)=><g transform={`translate(${X},${E})`}><Officer id={id+'o'+i} t={t} who={who} peek={up(i)} s={sc} look={lk}/></g>,hu=up(1),hy=lp(150,-92,hu);
 return <Full>{Sky}<Zoom at={[640,360,1+.035*a]}><Disc x={300} y={170} r={92} c="#ffc444" h="#ffe08c" o={.24}/>
  <g transform={`translate(${f1(1010-880*k)},${f1(452-664*k)}) scale(${k})`}>{place}<Named id={id+'b'} t={t} x={x} y={664} s={s} walk={walk} g={1} look={[.8,0]} lid={.12} w={150}/></g>
  {/* the near wall */}<path d={`M-80,${E}H1360V800H-80Z`} fill="#b82c5c"/><path d={`M-80,${E+118}H1360V800H-80Z`} fill="#90184c"/><path d={bx(-90,E-6,1460,44,20)} fill="#ff8c84"/><path d={`M-80,${E+38}H1360V${E+56}H-80Z`} fill="#7c1048"/>
  <Peek i={0} who={0} X={206} sc={1.75}/><Peek i={2} who={2} X={690} sc={1.75}/>
  {/* the middle one comes higher: finger on his lips */}<clipPath id={id+'m'}><rect x={200} y={0} width={480} height={E}/></clipPath><g clipPath={`url(#${id}m)`}><g transform={`translate(425,${f1(E+hy)}) scale(1.6)`}><OfficerHead id={id+'o1'} t={t} who={1} look={lk}/></g>
   <g transform={`translate(${f1(lp(70,0,sh))},${f1(lp(150,0,sh))})`} opacity={hu}><path d={tubeOf([[552,E+30,32],[534,E-6,27],[500,E-30,22]])} fill="#14b4b8"/><path d={`M492,${E-44}L508,${E-16}`} {...RD} stroke="#ffd02c" strokeWidth={15}/><path d={tubeOf([[492,E-34,25],[478,E-42,25]])+tubeOf([[470,E-48,13],[469,E-104,12]])} fill="#fff8ff"/><path d={`M482,${E-52}Q494,${E-44} 500,${E-32}M488,${E-64}Q504,${E-56} 510,${E-42}`} {...RD} stroke="#c8b8f0" strokeWidth={5}/></g></g>
  {hu>.6&&[-70,70].map(m=><path key={m} d={[-22,0,22].map(q=>tubeOf([[425+m*1.5+q,E-4,10.5],[425+m*1.5+q,E+18,9.5]])).join('')} fill="#ffffff"/>)}
 </Zoom></Full>};

/* -------------------------------------------------------------- tw_caught */
const caught=({l,t,id}:any)=>{const [,c1=2.22,c2=3.74,c3=6.5]=l?.cues||[],dur=l?.dur||8.6,q1=c2-.33;
 const Back=<Field id={id} c={['#065064','#0a6c70','#0e8c70']}/>;
 if(t<q1){const s=.8,os=.8,st=STRIDE.off0*os,T=c1-.4,a=.5,V=250,dist=(q:number)=>q<=0?0:q<T-a?q*V:q<T?(T-a)*V+V*a/2-V*(T-q)**2/(2*a):(T-a/2)*V,d=dist(t),ox=960+dist(T)-d,
   stop=go(t,T-.25,.5),h=go(t,c1-.05,.6);
  return <Full>{Back}<Zoom at={[640,360,1+.035*go(t,.2,q1-.5)]}><Mass x={120} y={560} w={420} h={330} c="#0a5864" d="#08485c"/><Mass x={1200} y={560} w={380} h={390} c="#0a5864" d="#08485c"/>
   {/* the low morning sun at the end of the lane */}<Disc x={770} y={500} r={116} c="#ffd45c" h="#fff0a0" o={.24}/>
   <path d="M-400,560H1700V1000H-400Z" fill="#086068"/><path d="M-400,638H1700V1000H-400Z" fill="#06505c"/>
   <Car x={180} y={656}/>
   <Shadow x={528} y={682} a={110} c="#043040"/><Boss id={id+'b'} t={t} x={520} y={680} s={s} look={[lp(.3,1,go(t,T*.55,.5)),lp(.3,0,go(t,T*.55,.5))]} lid={.16} cold={1} arms={['down','up',h*.93]}/>
   <Shadow x={ox} y={684} a={100} c="#043040"/><Officer id={id+'o'} t={t} who={0} x={ox} y={682} s={os} f={-1} walk={d/st} go={cl((T-t)/a)} look={[1,0]} arms={['down','stop',stop]}/>
  </Zoom></Full>}
 const nb=go(t,c2,.55),tip=go(t,c3,.6),wide=go(t,c3+.7,.3),os=1.8,ox=1040,oy=1308,a=go(t,q1,dur-q1-.3),
  note=<g transform="rotate(8) scale(.92)"><path d={bx(-34,-58,68,86,9)} fill="#fff8e8"/><path d={bx(-34,-58,68,20,9)} fill="#ff6458"/><path d="M-18,-22H18M-18,-6H18M-18,10H6" {...RD} stroke="#b8a0e8" strokeWidth={5}/><path d="M40,-48L8,10" {...RD} stroke="#ffc02c" strokeWidth={11}/><path d="M8,10L3,20" {...RD} stroke="#3c1280" strokeWidth={6}/></g>,
  ex=(u:number)=>ox-os*(2+.86*u),ey=(v:number)=>oy+os*(-492+v);
 return <Full>{Back}<Zoom at={[640,360,1+.04*a]}><Mass x={60} y={620} w={420} h={360} c="#0a5864" d="#08485c"/><Mass x={1180} y={620} w={420} h={300} c="#0a5864" d="#08485c"/><Disc x={740} y={490} r={100} c="#ffd45c" h="#fff0a0" o={.24}/><path d="M-200,600H1500V900H-200Z" fill="#086068"/>
  <BossHead id={id+'h'} t={t} x={360} y={452} s={.68} look={[lp(.4,1,go(t,c3-.1,.4)),lp(.2,0,go(t,c3-.1,.4))]} lid={lp(.2,.3,tip)} cold={1} lift={tip*.8}/>
  <Officer id={id+'o'} t={t} who={0} x={ox} y={oy} s={os} f={-1} look={[1,lp(lp(0,.7,nb),0,go(t,c2+1.3,.5))]} arms={['down','stop',nb]} held={nb>.05?note:undefined}/>
  {wide>0&&<g>{[[8,-6,16],[44,-7,15]].map(([u,v,r],i)=><g key={i}><path d={el(ex(u),ey(v),r*os*(.8+.2*wide),r*os*1.1*(.75+.25*wide))} fill="#ffffff"/><circle cx={f1(ex(u)-7)} cy={f1(ey(v)+1)} r={f1(8)} fill="#3c1c94"/><circle cx={f1(ex(u)-10)} cy={f1(ey(v)-3)} r={3} fill="#ffffff"/></g>)}</g>}
 </Zoom></Full>};

/* -------------------------------------------------------------- tw_clap */
const Van=({x,y,s,t}:any)=><g transform={`translate(${f1(x)},${f1(y+2*S(t*13))}) scale(${s})`}><path d="M-130,-30V-128Q-130,-152 -104,-152H50Q78,-152 94,-126L112,-96Q136,-90 136,-66V-30Z" fill="#2c48d0"/><path d="M-130,-78H130Q136,-72 136,-66V-58H-130Z" fill="#fff8f4"/><path d="M52,-134Q70,-134 80,-116L94,-94H52Z" fill="#a8e4ff"/><path d={bx(-50,-170,56,20,9)} fill={Math.floor(t*4)%2?'#6ce0ff':'#e8fcff'}/>{[-80,84].map(a=><g key={a}><path d={el(a,-28,30)} fill="#200c4c"/><path d={el(a,-28,12)} fill="#f4ecff"/></g>)}</g>;
const Plane=({x,y,r,s=1}:any)=><g transform={`translate(${f1(x)},${f1(y)}) rotate(${f1(r)}) scale(${s})`}>
 <path d="M-170,-10L-222,-132Q-224,-144 -212,-144H-170Q-156,-144 -146,-132L-76,-34Z" fill="#fff8f4"/><clipPath id="tw37tail"><path d="M-170,-10L-222,-132Q-224,-144 -212,-144H-170Q-156,-144 -146,-132L-76,-34Z"/></clipPath><g clipPath="url(#tw37tail)"><path d="M-240,-112H0V-92H-240Z" fill="#18a858"/><path d="M-240,-92H0V-74H-240Z" fill="#ffffff"/><path d="M-240,-74H0V-54H-240Z" fill="#e83048"/></g>
 <path d="M-212,-4C-180,-44 -120,-58 -40,-58H120C190,-56 228,-22 228,2C228,34 180,52 110,52H-60C-130,48 -190,22 -212,-4Z" fill="#fff8f4"/><path d="M-212,-4C-100,30 120,26 228,2C228,34 180,52 110,52H-60C-130,48 -190,22 -212,-4Z" fill="#ccd4fc"/>
 <path d={bx(-72,-36,62,42,19)+bx(16,-36,62,42,19)} fill="#2c5cc4"/><path d="M-58,-22Q-52,-30 -38,-30M30,-22Q36,-30 50,-30" {...RD} stroke="#a8e4ff" strokeWidth={8}/><path d="M150,-40Q196,-30 208,-8H148Q138,-10 140,-28Z" fill="#2c5cc4"/>
 <path d="M-30,14H66L-34,100Q-48,110 -70,104Z" fill="#a8b4f4"/><path d={bx(-176,-26,78,30,15)} fill="#a8b4f4"/></g>;
/** a bunch of flowers: leaves, five-petal heads, a paper wrap with stems and a ribbon; 0,0 = middle of the heads */
const Bunch=({x,y,a,s}:any)=><g transform={`translate(${f1(x)},${f1(y)}) rotate(${f1(a)}) scale(${f1(s)})`}>
 <path d="M-8,70L-18,104M0,70V108M8,70L18,104" {...RD} stroke="#38b848" strokeWidth={7}/>
 {[[-52,4,-62],[52,4,62],[-30,-28,-28],[30,-28,28],[0,-38,0],[-50,28,-100],[50,28,100]].map(([u,v,q],i)=><g key={i} transform={`translate(${u},${v}) rotate(${q})`}><path d="M0,-26Q20,-4 0,22Q-20,-4 0,-26Z" fill={i%2?'#54d048':'#8ce040'}/></g>)}
 <path d="M-46,18Q0,34 46,18L13,80H-13Z" fill="#fff0d8"/><path d="M8,28Q28,26 46,18L13,80H4Z" fill="#f4c890"/>
 {([[-30,2,'#ff4c7c','#ffe04c'],[30,2,'#ff8c2c','#fff4a0'],[0,-18,'#fff8ff','#ffc020'],[0,18,'#d848c8','#ffe04c']] as any[]).map(([u,v,c,m],i)=><g key={i} transform={`translate(${u},${v}) rotate(${i*23})`}>{[0,72,144,216,288].map(q=><ellipse key={q} cx={0} cy={-13} rx={8.5} ry={13} fill={c} transform={`rotate(${q})`}/>)}<circle r={7.5} fill={m}/></g>)}
 <path d="M0,66C-30,48 -32,82 0,70C32,82 30,48 0,66Z" fill="#e8285c"/><path d="M-4,70L-16,92M4,70L16,92" {...RD} stroke="#e8285c" strokeWidth={6}/></g>;
const clap=({l,t,id}:any)=>{const [,c1=4.32,c2=6.41,c3=7.83]=l?.cues||[],dur=l?.dur||9.8;
 if(t<c1){const up=go(t,.5,.5),P:any=[[185,696,0,1,1.06],[408,710,2,1,1.06],[872,710,5,-1,1.08],[1095,696,3,-1,1.1]],bounce=Math.abs(S(t*5.2));
  return <Full><Field id={id} c={['#8c1470','#ac1868','#c82c58']}/><Zoom at={[640,360,1+.04*go(t,.2,c1-.5)]}>
   <Disc x={640} y={90} r={80} c="#ff8cb0" h="#ffc8d8" o={.16}/><Mass x={130} y={270} w={360} h={130} c="#7c1070" d="#640c64"/><Mass x={1180} y={270} w={340} h={140} c="#7c1070" d="#640c64"/>
   <path d="M-200,262H1500V900H-200Z" fill="#701060"/><path d="M-200,330H1500V900H-200Z" fill="#9c1c60"/>
   <Van x={lp(360,960,ez(cl(t/c1)))} y={lp(312,286,cl(t/c1))} s={lp(1.15,.72,cl(t/c1))} t={t}/>
   {P.map(([x,y,who,f,s]:any,i:number)=><g key={i}><Shadow x={x} y={y} a={96} c="#3c0448"/><Soul id={id+'p'+i} t={t} who={who} x={x} y={y} s={s} f={f} clap={clapAt(t,i+1)} mouth="ha" joy={i%2} look={[.4,0]} bob={-5*(1-clapAt(t,i+1))}/></g>)}
   <Shadow x={640} y={716} a={104} c="#3c0448"/><Soul id={id+'c'} t={t} who={1} x={640} y={714-16*bounce*up} s={1.12} mouth="ha" joy={1} look={[.2,-.3]} nr={[lp(-62,-118,up),lp(140,-78-10*bounce,up),'open',-10,1,1]} fr={[lp(72,128,up),lp(138,-78-10*bounce,up),'open',10,-1,-1]}/>
  </Zoom></Full>}
 const u=t-c1,d=go(t,c3-.3,1.5),px=lp(lp(70,560,cl(u/(c3-c1-.3))),700,d),py=lp(205+10*S(t*1.7),238,d),/* on "flies" it rocks its wings and climbs a little */rock=t>c2&&t<c2+.9?S((t-c2)/.9*Math.PI*2)*(1-(t-c2)/.9*.4):0,pr=lp(-3,6,S(Math.PI*d))-9*rock,wv=go(t,c3,.35),
  bq=go(t,c3+.15,1.2),bxx=px-20,byy=lp(py+60,392,bq),sw=6*S(t*2.6)*(1-.4*bq);
 return <Full><Field id={id} c={['#08348c','#0c54b4','#1c7cd0']}/><Zoom at={[640,360,1+.035*go(t,c1,dur-c1-.3)]}><Disc x={1060} y={130} r={70} c="#fff08c" h="#d8f4ff" o={.2}/>
  <path d="M-200,520H1500V900H-200Z" fill="#0a4494"/><path d={`M-200,612q90,-14 180,0t180,0t180,0t180,0t180,0t180,0t180,0t180,0t180,0V900H-200Z`} fill="#083880" transform={`translate(${f1(18*S(t*.8))},0)`}/>
  {[0,1,2].map(i=>{const q=((t*.35+i/3)%1);return <circle key={i} cx={f1(1092+40*q*q+8*S(i*2+t))} cy={f1(286-150*q)} r={f1(16+26*q)} fill="#d8ecff" opacity={(.6*(1-q)).toFixed(2)}/>})}
  <path d="M470,640C560,590 640,570 760,540C860,510 960,450 1050,300Q1060,286 1082,288H1112Q1132,288 1140,304C1190,420 1260,520 1400,600V660C1100,700 700,690 470,640Z" fill="#14887c"/><path d="M1096,288H1112Q1132,288 1140,304C1190,420 1260,520 1400,600V660L1180,664C1200,520 1120,400 1096,288Z" fill="#0c6c74"/><path d="M1050,300Q1060,286 1082,288H1112Q1132,288 1140,304L1152,330L1126,318L1108,342L1088,318L1062,338L1040,318Z" fill="#ff7c4c"/><path d="M470,640C700,692 1100,700 1400,656V672C1100,718 700,710 470,648Z" fill="#ffd47c"/>
  {[[600,620,1,.36],[760,628,0,.34],[902,622,2,.5]].map(([x,y,who,s],i)=><g key={i}><Shadow x={x} y={y} a={44} c="#043c4c"/><Officer id={id+'o'+i} t={t} who={who} x={x} y={y} s={s} f={who===0&&px>760?1:x>px?-1:1} look={[.6,-.8]} arms={['down','stop',wv*(.82+.18*S(t*9+i*2))]}/></g>)}
  {bq>0&&<><path d={`M${f1(px-20)},${f1(py+44)}Q${f1(bxx+sw)},${f1((py+byy)/2)} ${f1(bxx+sw*2)},${f1(byy+40)}`} {...RD} stroke="#fff4dc" strokeWidth={5}/><Bunch x={bxx+sw*2} y={byy} a={-sw} s={.55+.6*go(t,c3+.15,.4)}/></>}
  <Plane x={px} y={py-16*Math.abs(rock)} r={pr} s={.95}/>
 </Zoom></Full>};
export const andrea37:any={tw_arrive:arrive,tw_caught:caught,tw_clap:clap};
export const andrea37Colors:any={tw_arrive:'#e86434',tw_caught:'#0e8c70',tw_clap:'#c82c58'};
