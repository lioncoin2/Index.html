import React from 'react';
import {registerRoot, Composition, AbsoluteFill, useCurrentFrame, random, Audio, Img, staticFile, Easing, interpolate} from 'remotion';
import '@fontsource/ibm-plex-sans-arabic/700.css';
import {ip, F} from './lib';
import M from './motion.json';
/* All positions are the reference's own units (854x480); one scale brings them to 1280x720. */
const K=1280/854, W=854, H=480, T=(s:number)=>s*30, img=staticFile;
const cl={extrapolateLeft:'clamp' as const, extrapolateRight:'clamp' as const};
const at=(a:number[][],f:number)=>a[Math.max(0,Math.min(a.length-1,Math.round(f)))];
const io=(f:number,a:number,b:number,x=0,y=1)=>interpolate(f,[T(a),T(b)],[x,y],{...cl,easing:Easing.inOut(Easing.cubic)});
const out=(f:number,a:number,b:number,x=0,y=1)=>interpolate(f,[T(a),T(b)],[x,y],{...cl,easing:Easing.out(Easing.cubic)});
const back=(f:number,a:number,b:number)=>interpolate(f,[T(a),T(b)],[0,1],{...cl,easing:Easing.out(Easing.back(1.6))});
const Svg=({children,st}:any)=><svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position:'absolute',left:0,top:0,overflow:'visible',...st}}>{children}</svg>;
const P=({n,x,y,w,r=0,flip=1,o=1,st={}}:any)=><Img src={img(n)} style={{position:'absolute',left:x,top:y,width:w,maxWidth:'none',opacity:o,transform:`translate(-50%,-50%) rotate(${r}deg) scaleX(${flip})`,...st}}/>;

/* ---- villain rig: head follows the measured track, body lags behind it ---- */
const Body=({f,o}:any)=>{const [x,y,d]=at(M.head,f-4),[x2,y2]=at(M.head,f-9),s=d/106;const w=235*s;
 return <Svg st={{opacity:o}}>
  <filter id="wv" x="-40%" y="-40%" width="180%" height="180%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.016" seed="4" numOctaves="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale={16+Math.sin(f/12)*13} xChannelSelector="R" yChannelSelector="G"/></filter>
  <g fill="#230a4d">{[[-62,-52,38],[58,-60,42],[-92,8,34],[95,4,38],[-70,66,42],[72,72,44],[0,-82,44],[0,95,50]].map(([a,b,r],i)=><circle key={i} cx={x2+a*s+Math.sin(f/9+i*2)*7} cy={y2+b*s+Math.cos(f/11+i*1.7)*7} r={r*s*(1+.14*Math.sin(f/8+i*2.3))}/>)}</g>
  <g fill="#3a1080">{[[-48,-70,24],[70,-34,24],[-86,44,22],[60,104,24]].map(([a,b,r],i)=><circle key={i} cx={x2+a*s+Math.cos(f/10+i*2)*9} cy={y2+b*s+Math.sin(f/8+i)*8} r={r*s*(1+.22*Math.sin(f/7+i*1.9))}/>)}</g>
  <image href={img('smoke.png')} x={x2-w/2} y={y2-w*.38} width={w} height={w*1.394} filter="url(#wv)" transform={`rotate(${(x2-x)*.35+Math.sin(f/18)*4} ${x} ${y})`}/></Svg>};
const Head=({f,o}:any)=>{const [x,y,d,rot]=at(M.head,f);const w=d*3.0,h=w*897/880;const shut=M.blink.some(([a,b])=>f>=a&&f<=b);
 const open=(f<284?io(f,2.6,3.5)*(1-io(f,7.8,8.3,0,.5)):1)*(.75+.25*Math.sin(f/6)*Math.sin(f/17));const j=open*w*.038;
 const S:any={position:'absolute',left:0,top:0,width:w,maxWidth:'none'};
 return <div style={{position:'absolute',left:x-w*.5,top:y-h*.4883,width:w,height:h,opacity:o,transformOrigin:'50% 48.83%',transform:`rotate(${rot}deg)`}}>
  <Img src={img('jaw.png')} style={{...S,filter:'brightness(.22)'}}/><Img src={img('jaw.png')} style={{...S,transform:`translateY(${j}px)`}}/><Img src={img(shut?'shut_up.png':'head_up.png')} style={S}/></div>};
/** hand: x,y = palm centre, dir = where the fingers point; the four claws bend on their joints */
const TIP=[[66,574],[366,644],[676,624],[941,604]];
const Hand=({k,w=112,o=1,flip=1,f}:any)=>{const [x,y,dir]=at(k,f);const h=w*895/1003;const v=at(k,f+2)[1]-at(k,f-2)[1];
 const S:any={position:'absolute',left:0,top:0,width:w,maxWidth:'none'};
 return <div style={{position:'absolute',left:x-w*.5,top:y-h*.52,width:w,height:h,opacity:o,transformOrigin:'50% 52%',transform:`rotate(${dir-90+Math.sin(f/13+w)*3}deg) scaleX(${flip})`}}>
  {TIP.map(([px,py],i)=><Img key={i} src={img(`tip${i}.png`)} style={{...S,transformOrigin:`${px/10.03}% ${py/8.95}%`,transform:`rotate(${(i<2?-1:1)*(Math.sin(f/7+i*1.1)*11-4-Math.max(-10,Math.min(10,v)))}deg)`}}/>)}
  <Img src={img('palm.png')} style={S}/></div>};

/* ---- shot 1 ---- */
const Puff=({x,y,s,c,o}:any)=><g transform={`translate(${x},${y}) scale(${s})`} fill={c} opacity={o}><circle r="60"/><circle cx="64" cy="17" r="47"/><circle cx="-64" cy="20" r="44"/><circle cx="24" cy="-34" r="42"/><rect x="-106" y="20" width="212" height="44" rx="22"/></g>;
const Stone=({x,base,s,flip=1,f0=''}:any)=><P n="grave.png" x={x} y={base-84*s} w={180*s} flip={flip} st={f0?{filter:f0}:{}}/>;
const Shot1=()=>{const f=useCurrentFrame();
 const [sx,sy,ss]=at(M.stone,f); const base=sy+98*ss;            // foot of the main stone
 const env=io(f,4.7,5.6), sky=io(f,7.1,8.2), z=ss/.96;            // surroundings, final wide view
 const rise=ip(f,T(1.72),T(1.95)); const front=f>=T(1.1), frontR=f>=T(1.55);
 const row=(dx:number)=>sx+dx*z;
 const hw=interpolate(ss,[.7,1,1.5],[88,108,150],cl);
 const hL=<Hand f={f} k={M.handL} w={hw} o={ip(f,T(.25),T(.35))}/>, hR=<Hand f={f} k={M.handR} w={hw} flip={-1} o={ip(f,T(.7),T(.78))}/>;
 const free=f>=T(4.55);
 return <AbsoluteFill style={{width:W,height:H,background:'#3b0712',overflow:'hidden'}}>
  <AbsoluteFill style={{background:'radial-gradient(ellipse at 52% 48%, #ff4a14, #cf1010 32%, #8a0b16 58%, #3b0712 100%)'}}/>
  <Svg st={{opacity:1-env}}><linearGradient id="cn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffd25a" stopOpacity=".62"/><stop offset="1" stopColor="#ff9a20" stopOpacity="0"/></linearGradient>
   <path d={`M${sx-110*ss},-5 H${sx+110*ss} L${sx+165*ss},${base} H${sx-165*ss}Z`} fill="url(#cn)" opacity={1-io(f,1.2,2.6)}/>
   {[[470,95,100,52],[565,165,88,42]].map(([x,y,w,h],i)=><rect key={i} x={sx+(x-w/2-sx)*ss/1.5+Math.sin(f/25+i)*5} y={y-h/2+(1.52-ss)*70} width={w*ss/1.5} height={h*ss/1.5} rx={h*ss/3} fill="#e3240c" opacity=".7" style={{filter:'blur(3px)'}}/>)}</Svg>
  <Img src={img('yard.jpg')} style={{position:'absolute',left:0,top:0,width:W,height:H,opacity:env,transformOrigin:'48% 60%',transform:`scale(${1.0+Math.max(0,(ss-.71))*2.1})`}}/>
  {/* rows of graves behind */}
  <div style={{position:'absolute',inset:0,opacity:env}}>{[[-138,.3,46],[-92,.42,62],[-48,.56,86]].map(([dy,s,gap],r)=>new Array(26).fill(0).map((_,i)=>{const x=sx+((i-13)*gap+(r%2)*gap/2+(random('g'+r+i)-.5)*14)*z;return x<-60||x>W+60?null:<Stone key={r+'-'+i} x={x} base={base+dy*z*(.55+.45*sky)+ (random('h'+r+i)-.5)*5} s={s*z} flip={random('f'+r+i)>.5?1:-1} f0={`brightness(${.62+r*.1}) saturate(1.25) hue-rotate(-12deg)`}/>}))}</div>
  <div style={{position:'absolute',inset:0,clipPath:f<T(4.6)?`inset(-200px -200px ${H-base+4}px -200px)`:undefined}}><Body f={f} o={rise}/></div><Head f={f} o={rise}/>
  {/* front row */}
  <div style={{position:'absolute',inset:0,opacity:io(f,4.8,5.5)}}>{[-740,-560,-388,-190,212,412,596,770].map((dx,i)=><Stone key={i} x={row(dx)} base={base-6*z} s={.97*z} flip={i%2?1:-1} f0="brightness(.9) saturate(1.15) hue-rotate(-8deg)"/>)}</div>
  <Svg><ellipse cx={sx} cy={base+4*ss} rx={152*ss} ry={34*ss} fill="#ff9d1e" opacity={.85*(1-io(f,5.4,6.8))}/><ellipse cx={sx} cy={base+2*ss} rx={118*ss} ry={24*ss} fill="#ffc23c" opacity={.6*(1-io(f,5.4,6.8))}/></Svg>
  {!front&&hL}{!frontR&&hR}
  <Stone x={sx-1} base={base+10*ss} s={ss*1.04}/>
  {front&&hL}{frontR&&hR}
  {/* dark out-of-focus graves in front */}
  <Svg st={{opacity:io(f,5.2,6),filter:'blur(4px)'}}>{[[60,1.1],[410,1.35],[790,1.2]].map(([x,s],i)=><path key={i} transform={`translate(${sx+(x-sx)*(.6+.55*z)},${505-z*18}) scale(${s*z})`} d="M-75,70 V-10 C-75,-85 75,-85 75,-10 V70Z" fill="#35090f"/>)}</Svg>
  {/* smoke that opens as the camera pulls back */}
  <Svg st={{filter:'blur(2px)'}}>{[[60,90,1.5,0],[120,240,1.2,0],[30,330,1,2],[800,60,1.3,2],[830,250,1.1,1],[90,430,1.1,1],[790,430,1.2,1],[700,20,1,0]].map(([x,y,s,c],i)=>{const e=(1.52-ss)*150+env*170*(1+sky);const sg=x<427?-1:1;return <Puff key={i} x={x+sg*e*.55+Math.sin(f/30+i)*10} y={y+Math.cos(f/34+i)*8} s={s} c={['#c98d72','#5a0b16','#7d1a1c'][c]} o={[.42,.6,.5][c]*(1-env*.45)*(1-sky*.8)}/>})}</Svg>
  <Svg>{new Array(26).fill(0).map((_,i)=><circle key={i} cx={random('e'+i)*W+Math.sin(f/20+i)*12} cy={H-((f*(.7+random('v'+i)*1.3)+random('p'+i)*H)%H)} r={.8+random('r'+i)*1.8} fill="#ffc25a" opacity=".6"/>)}</Svg>
  <AbsoluteFill style={{background:'radial-gradient(ellipse at 50% 50%, transparent 50%, #16020aa8 100%)'}}/></AbsoluteFill>};

/* ---- shot 2 ---- */
const Glow=({x,y,rx,t,f}:any)=>{if(f<T(t))return null;const k=out(f,t,t+.5),p=((f-T(t))/36)%1;return <g transform={`translate(${x},${y})`}><ellipse rx={rx*(.75+.75*p)*k} ry={rx*(.75+.75*p)*.33*k} fill="#f26a12" opacity={.95*(1-p)}/><ellipse rx={rx*.86*k} ry={rx*.28*k} fill="#e3150f"/></g>};
const Cluster=({x,y,s,t,f,seed}:any)=><><Svg><Glow x={x} y={y+9*s} rx={66*s} t={t} f={f}/></Svg>{[[-34,-3,38],[30,-6,36],[-6,-10,44],[-52,8,26],[50,7,28],[10,8,34]].map(([a,b,w],i)=><P key={i} n="city.png" x={x+a*s} y={y+b*s-6*s} w={w*s} flip={random(seed+i)>.5?1:-1}/>)}</>;
const Label=({x,y,w,h=36,c,b,a,z,children,f}:any)=>{const k=out(f,a,a+.45)*(z?1-io(f,z,z+.55):1);const up=out(f,a+.28,a+.6);return k<=0?null:<div style={{position:'absolute',left:x-w*k/2,top:y-h/2,width:w*k,height:h,boxSizing:'border-box',overflow:'hidden',background:c,border:`3px solid ${b}`}}><div style={{position:'absolute',left:'50%',top:'50%',transform:`translate(-50%,${-50+(1-up)*110}%)`,color:'#fff',font:`700 21px/1 ${F}`,whiteSpace:'nowrap',direction:'rtl'}}>{children}</div></div>};
const Txt=({x,y,a,z,children,f,c='#ffa21e'}:any)=>{const k=out(f,a,a+.4),e=z?io(f,z,z+.3):0;return f<T(a)||e>=1?null:<div style={{position:'absolute',left:x,top:y,transform:'translate(-50%,-50%)',overflow:'hidden',padding:'3px 4px',whiteSpace:'nowrap'}}><div style={{transform:`translateY(${(1-k+e)*110}%)`,color:c,font:`700 22px/1.25 ${F}`,direction:'rtl',textShadow:'0 1px 5px #000c'}}>{children}</div></div>};
const Line=({p,a,z,d=.45,f}:any)=>f<T(a)||(z&&f>T(z+.3))?null:<path d={p} fill="none" stroke="#ffa81e" strokeWidth="3.6" strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1-out(f,a,a+d)*(z?1-io(f,z,z+.3):1)} style={{filter:'drop-shadow(0 0 3px #ff7a00)'}}/>;
const Icons=({x0,y0,a,z,base,hot,ha,hd,n,f}:any)=>new Array(28).fill(0).map((_,i)=>{const c=i%7,r=Math.floor(i/7),on=i>=28-n;const s=out(f,a+r*.36+c*.055,a+r*.36+c*.055+.3)*(1-io(f,z+c*.02,z+.3+c*.02));const q=on?ip(f,T(ha+(hd?(i-(28-n))*hd:0)),T(ha+.4+(hd?(i-(28-n))*hd:0))):0;return s<=0?null:<g key={i} transform={`translate(${x0+c*26.4},${y0+r*47+16}) scale(${s})`}>{[[base,1],[hot,q]].map(([col,o]:any,k)=><g key={k} fill={col} opacity={o}><circle cy="-26" r="6.5"/><path d="M-9,0 V-12 Q-8,-20 0,-20 Q8,-20 9,-12 V0Z"/></g>)}</g>});
const Shot2=()=>{const f=useCurrentFrame();const t=f/30,d=(t-10)*.65,p=(t-18)*1.45,q=(t-14)*1.1; // measured slow pans of planet and panels
 const [gx,gy]=at(M.glow,f);const flare=ip(f,T(28.5),T(29.4));
 return <AbsoluteFill style={{width:W,height:H+110,overflow:'hidden',background:'#05031c'}}>
  <Img src={img('space.jpg')} style={{position:'absolute',left:-30-d*.4,top:-14,width:W+60,height:H+34}}/>
  <Svg><radialGradient id="rg"><stop offset="0" stopColor="#ff2414" stopOpacity=".8"/><stop offset="1" stopColor="#ff2414" stopOpacity="0"/></radialGradient><circle cx={gx} cy={gy} r="235" fill="url(#rg)"/>
   {new Array(55).fill(0).map((_,i)=><circle key={i} cx={random('a'+i)*W} cy={random('b'+i)*300} r={.6+random('c'+i)*1.3} fill={i%3?'#ffd9e0':'#8ff2ff'} opacity={.4+.45*Math.sin(f/11+i)}/>)}</Svg>
  <Body f={f} o={1}/>
  <Hand f={f} k={M.handL} w={104}/>
  <Head f={f} o={1}/>
  <Img src={img('planet.png')} style={{position:'absolute',maxWidth:'none',width:1290,left:425-645+d,top:345-490}}/>
  <Cluster f={f} x={258+d} y={385} s={.95} t={10.45} seed="a"/><Cluster f={f} x={418+d} y={360} s={.55} t={18.2} seed="b"/><Cluster f={f} x={695+d} y={422} s={.85} t={13.6} seed="c"/><Cluster f={f} x={432+d} y={446} s={1.25} t={17.35} seed="d"/>
  <Svg><radialGradient id="yg"><stop offset="0" stopColor="#fffbb0"/><stop offset=".4" stopColor="#ffee22" stopOpacity=".75"/><stop offset="1" stopColor="#ffee00" stopOpacity="0"/></radialGradient><ellipse cx={440+d} cy="415" rx={125*flare} ry={92*flare} fill="url(#yg)" opacity={.85+.15*Math.sin(f/4)}/>
   <Line f={f} p={`M${255+d},352 L${255+q},313 L${245+q},308`} a={10.65} z={16.75}/><Line f={f} p={`M${690+d},395 L${672+q},333 L${672+q},310`} a={12.95} z={17}/>
   <Line f={f} p={`M${372+d},428 L${280+p*.4},226 L${232+p*.4},225`} a={17.4}/><Line f={f} p={`M${695+d},397 L728,357 L728,330`} a={24.65}/>
   <Icons f={f} x0={87+q} y0={110} a={10} z={16.55} base="#1f86a3" hot="#ff8c12" ha={12.05} n={10}/><Icons f={f} x0={612} y0={113} a={13} z={16.95} base="#b23cf0" hot="#ff9d12" ha={14.45} hd={.045} n={11}/>
   {/* life expectancy */}
   <g transform={`translate(${47+p},240) scale(${back(f,17.65,18)})`} fill="#1f86a3"><circle cy="-28" r="8"/><path d="M-11,2 V-10 Q-10,-20 0,-20 Q10,-20 11,-10 V2Z"/></g>
   <linearGradient id="br"><stop offset="0" stopColor="#17607c"/><stop offset="1" stopColor="#0c2a48"/></linearGradient><rect x={72+p} y="218" width={140*io(f,18,19.3)} height="17" fill="url(#br)"/>
   {f>T(19.35)&&<rect x={212+p-32*io(f,19.35,20.4)} y="218" width={32*io(f,19.35,20.4)} height="17" fill="#e8130d" stroke="#ffa81e" strokeWidth="2.4"/>}
   <g transform={`translate(652,313) scale(${back(f,25.45,25.8)})`}><circle r="11" fill="#fff"/><rect x="-6.5" y="6" width="13" height="8" rx="2" fill="#fff"/><circle cx="-4.5" r="3.3" fill="#2a0a55"/><circle cx="4.5" r="3.3" fill="#2a0a55"/></g></Svg>
  <Label f={f} x={165+q} y={50} w={110} c="#0c93a3" b="#35d5cf" a={10} z={16.5}>البالغين</Label><Label f={f} x={690} y={57} w={132} c="#7a10b0" b="#d75cff" a={13.05} z={16.4}>الحوامل</Label>
  <Txt f={f} x={160+q} y={291} a={11.1} z={16.65}>أكثر من الثلث</Txt><Txt f={f} x={677} y={293} a={13.35} z={17}>حوالي ٤٠٪</Txt>
  <Label f={f} x={130+p} y={163} w={150} c="#0a5fae" b="#35b8ee" a={17.75}>متوسط العمر</Label><Txt f={f} x={194+p} y={260} a={20.25}>ناقص ٢٠ سنة</Txt>
  <Txt f={f} x={735} y={313} a={25.15} c="#ffd9c0">وفيات هائلة</Txt>
  <Hand f={f} k={M.handR} w={108} flip={-1}/></AbsoluteFill>};

const Video=()=>{const f=useCurrentFrame();
 const p=interpolate(f,[282,285,288,290,293,297,301],[0,.04,.16,.4,.775,.955,1],cl);const v=interpolate(f,[282,286,290,295,300],[0,9,10,5,0],cl);
 const layer=(y:number,c:any)=><AbsoluteFill style={{transform:`translateY(${y}px)`,filter:v>.2?'url(#mb)':undefined,width:W,height:H}}>{c}</AbsoluteFill>;
 return <AbsoluteFill style={{background:'#5c0716',overflow:'hidden'}}><svg width="0" height="0" style={{position:'absolute'}}><filter id="mb" x="0" y="-10%" width="100%" height="120%"><feGaussianBlur stdDeviation={`${v*.12} ${v*1.7}`}/></filter></svg>
  <div style={{width:W,height:H,transform:`scale(${K})`,transformOrigin:'0 0',position:'relative'}}>{p<1&&layer(p*H,<Shot1/>)}{p>0&&layer((p-1)*H,<Shot2/>)}</div></AbsoluteFill>};
registerRoot(()=><Composition id="v3" component={Video} width={1280} height={720} fps={30} durationInFrames={900}/>);
