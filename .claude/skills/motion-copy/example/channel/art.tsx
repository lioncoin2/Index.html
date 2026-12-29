/** picture (800x800, shown as a circle) and banner (2560x1440; all writing inside the middle 1544x423, desktop shows the middle strip 2560x423) of a channel in the look `bright`: day on the left, night on the right. make.sh runs it. A channel picture must say what the channel is about; no split or lone globe: the studied channel already has that sign, and copying picture, banner or colour scheme breaks the impersonation rule of the video site */
import React from 'react';import {renderToStaticMarkup as Rn} from 'react-dom/server';import {writeFileSync} from 'fs';
import {R} from '../../engine/src/things/kit';import {soft} from '../../engine/src/things/parts';
import {Shine,INK,Soft,Close} from '../../engine/src/things/bright';
import {AskCoin} from '../../engine/src/things/badge';
import {ToyBike,ToyGuitar,ToyBall,ToyKnight,SproutBed} from '../../engine/src/things/bright1';
import {LabBot,LabGlass,ToyDuck} from '../../engine/src/things/bright3';
import {PaintCat} from '../../engine/src/things/bright8';
const [A,B_,LINE]=process.argv.slice(2);
const S=Math.sin,C=Math.cos,TAU=Math.PI*2,N=(n:number)=>Array.from({length:n},(_,i)=>i),f=(v:number)=>v.toFixed(1),RD:any={fill:'none',strokeLinecap:'round',strokeLinejoin:'round'};
const ell=(x:number,y:number,a:number,b:number)=>`M${f(x-a)},${f(y)}a${a},${b} 0 1 1 ${2*a},0a${a},${b} 0 1 1 ${-2*a},0Z`;
const STAR='M0,-1Q.1,-.1 1,0Q.1,.1 0,1Q-.1,.1 -1,0Q-.1,-.1 0,-1Z';
const Lin=({id,a,b,c}:any)=><linearGradient id={id} gradientUnits="userSpaceOnUse" x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]}>{c.map((q:any,i:number)=><stop key={i} offset={q[1]} stopColor={q[0]}/>)}</linearGradient>;
const Rad=({id,x,y,r,c}:any)=><radialGradient id={id} gradientUnits="userSpaceOnUse" cx={x} cy={y} r={r}>{c.map((q:any,i:number)=><stop key={i} offset={q[1]} stopColor={q[0]} stopOpacity={q[2]??1}/>)}</radialGradient>;
const Rays=({x,y,n=14,r=900,c='#fff',o=.12}:any)=><path d={N(n).map(i=>{const a=i/n*TAU+.1,w=TAU/n*.25;return `M${x},${y}L${f(x+C(a-w)*r)},${f(y+S(a-w)*r)}L${f(x+C(a+w)*r)},${f(y+S(a+w)*r)}Z`}).join('')} fill={c} opacity={o}/>;
const Svg=({w,h,children}:any)=><svg xmlns="http://www.w3.org/2000/svg" width={w} height={h} viewBox={`0 0 ${w} ${h}`}>{children}</svg>;
const Sky=({w,h,x,y}:any)=><><Lin id="bg" a={[0,0]} b={[w*.75,h]} c={[['#0c9cb4',0],['#3430c4',.3],['#7c1cc4',.6],['#f43c9c',1]]}/><rect width={w} height={h} fill="url(#bg)"/><Rays x={x} y={y} c="#ffd8ff" o={.1} r={w}/><Rad id="gl" x={x} y={y} r={h*.55} c={[['#ffb43c',.45,.95],['#ff5ca0',.7,.45],['#ff5ca0',1,0]]}/><rect width={w} height={h} fill="url(#gl)"/></>;
const stars=(L:number[][])=>L.map(([X,Y,z],i)=><path key={i} transform={`translate(${X},${Y}) scale(${z})`} d={STAR} fill={i%2?'#b4ffe8':'#fff07c'}/>);
export const A1=()=><Svg w={800} h={800}><Lin id="bg" a={[40,60]} b={[700,780]} c={[['#1cb4c4',0],['#4c30d8',.38],['#8c1cc4',.7],['#ec2c9c',1]]}/><rect width={800} height={800} fill="url(#bg)"/><Rays x={400} y={400} o={.1}/>{stars([[170,250,22],[668,420,22],[640,190,16],[180,560,18]])}<At x={390} y={413} k={.92}><AskCoin id="t"/></At></Svg>;
const hill=(P:number[][],W=2560,H=1440)=>soft(P)+`V${H+80}H-80Z`,H=(s:number,y0:number,h:number)=>N(18).map(i=>[-80+i*160,y0-h*(.55*S(i*.8+s)+.45*S(i*1.7+s*2.3))]);
const T=({x,y,s,c='#fff',children}:any)=><g fontFamily="'IBM Plex Sans Arabic'" fontWeight={700} fontSize={s} letterSpacing={s*.01}><text x={x} y={y+s*.07} fill="#2c1080">{children}</text><text x={x} y={y} fill={c}>{children}</text></g>;
const At=({x,y,k=1,a=0,children}:any)=><g transform={`translate(${x},${y}) rotate(${a}) scale(${k})`}>{children}</g>;
export const B=()=><Svg w={2560} h={1440}><Lin id="bg" a={[0,300]} b={[2560,900]} c={[['#ffc42c',0],['#ff7c4c',.22],['#ec2c9c',.42],['#6c1cc4',.62],['#2c1cac',.8],['#0c7cb4',1]]}/><rect width={2560} height={1440} fill="url(#bg)"/><Rays x={700} y={705} n={22} r={2700} c="#fff0ff" o={.08}/>
 <circle cx={150} cy={330} r={150} fill="#fff07c"/><circle cx={150} cy={330} r={210} fill="#fff07c" opacity={.25}/><path d="M2330,190a150,150 0 1 0 110,240a120,120 0 0 1 -110,-240Z" fill="#c4b8ff"/>
 {N(46).map(i=>{const X=1300+R('bx'+i)*1260,Y=40+R('by'+i)*780,z=R('bz'+i);return z>.72?<path key={i} transform={`translate(${f(X)},${f(Y)}) scale(${f(9+16*R('bq'+i))})`} d={STAR} fill={i%2?'#fff07c':'#b4ffe8'} opacity={X<2060&&Y>500?0:.95}/>:<circle key={i} cx={X} cy={Y} r={3+3*z} fill="#b49cff" opacity={X<2060&&Y>500?0:.8}/>})}
 {[[520,250,1.5,'#ffe0a4','#ff9c5c'],[900,130,1,'#ff9cc0','#f45ca8'],[1750,210,1.3,'#5c48e0','#4428bc']].map(([X,Y,k,c,d]:any,i)=><At key={i} x={X} y={Y} k={k}><path d={[[-120,0,56],[-50,-36,72],[40,-44,84],[120,-6,58]].map(q=>ell(q[0],q[1],q[2],q[2])).join('')+ell(3,14,172,46)} fill={c}/><path d={[[-90,34,50],[20,28,64],[112,36,42]].map(q=>ell(q[0],q[1],q[2],q[2]*.8)).join('')} fill={d}/></At>)}
 <Lin id="h1" a={[0,0]} b={[2560,0]} c={[['#ff6c5c',0],['#d42c9c',.35],['#5c1cb4',.65],['#1c5cb4',1]]}/><path d={hill(H(1.2,900,60))} fill="url(#h1)"/><Lin id="h2" a={[0,0]} b={[2560,0]} c={[['#f43c7c',0],['#9c20b0',.35],['#3814a0',.65],['#0c4494',1]]}/><path d={hill(H(3.4,985,50))} fill="url(#h2)"/><Lin id="h3" a={[0,0]} b={[2560,0]} c={[['#b41c94',0],['#6414a4',.4],['#200c84',.7],['#0c2474',1]]}/><path d={hill(H(5,1110,40))} fill="url(#h3)"/>
 <ToyBike id="bi" x={175} y={925} k={.8}/><At x={428} y={928} k={.85}><ToyDuck id="du"/></At>
 <At x={2140} y={925} k={1.05}><LabGlass id="f1" r={70} h={170} lv={.6} t={1} c={INK.lime} on={.9} bub={[]}/></At><At x={2285} y={690} k={1.05}><LabBot id="bo" on={1} grab={.3} t={1}/></At><At x={2440} y={935} k={1.05}><SproutBed id="sp" t={1} sprout={1} leaf={1}/></At>
 {[[330,1130,1.4],[860,1190,1],[1750,1180,1.1],[2280,1150,1.5]].map(([X,Y,k],i)=><At key={i} x={X} y={Y} k={k}><path d="M0,60V-30" {...RD} stroke="#200c74" strokeWidth={14}/><path d={ell(-24,-56,38,34)+ell(20,-76,44,44)+ell(44,-40,26,24)} fill={['#ff9c3c','#ff5ca0','#2c8cd8','#1cb4a4'][i]}/></At>)}
 <Rad id="gl" x={690} y={715} r={330} c={[['#fff0a4',.4,.8],['#ff9c5c',.7,.35],['#ff9c5c',1,0]]}/><circle cx={690} cy={715} r={330} fill="url(#gl)"/><At x={690} y={718} k={.55}><AskCoin id="t"/></At>
 <T x={925} y={675} s={150}>{A}</T><T x={925} y={820} s={172} c="#ffe04c">{B_}</T><path d="M964,848h650a34,34 0 0 1 0,68h-650a34,34 0 0 1 0,-68Z" fill="#1c0c74"/><g fontFamily="'IBM Plex Sans Arabic'" fontWeight={700}><text x={964} y={896} fontSize={42} fill="#8cf4ff">{LINE}</text></g></Svg>;
writeFileSync('o.json',JSON.stringify({picture:[800,800,Rn(A1())],banner:[2560,1440,Rn(B())]}));
