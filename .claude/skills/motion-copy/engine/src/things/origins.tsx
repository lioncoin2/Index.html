/** Where a machine's mind comes from: first talk, the same task twice, a typed page, a wall of digits. Whole pictures (x 640, y 360, w 1280), drawn 960x540. Own designs. The caption band (y 450-510) stays free of anything that must be read. */
import React from 'react';
import {tone,mix,R,go,LG,Say} from './kit';
import {S9,lin} from './escape';
import {blur,pop} from './arena';
import {Mind,Man} from './learn';
import {minds} from './minds';
const sl=(v:string)=>`url(#${v})`,LN={fill:'none',strokeLinecap:'round' as const,strokeLinejoin:'round' as const};
const ar=(v:any)=>String(v).replace(/\d/g,(d:any)=>'٠١٢٣٤٥٦٧٨٩'[d]);
/** speech bubble with its right edge at x; me = blue, else white */
export const Bub=({x,y,w,h=66,txt,k=1,me,s=32,dots,t=0}:any)=>k>0?<g transform={`translate(${me?x:x-w},${y}) scale(${k})`}><g transform={`translate(${me?-w:0},0)`}><rect x={5} y={7} width={w} height={h} rx={24} fill="#7a1c10" opacity={.3}/><rect width={w} height={h} rx={24} fill={me?'#1a6cf0':'#fff'}/><path d={me?`M${w-34},${h-4} L${w+16},${h+16} L${w-8},${h-26}Z`:`M34,${h-4} L-16,${h+16} L8,${h-26}Z`} fill={me?'#1a6cf0':'#fff'}/>{dots?[0,1,2].map(i=><circle key={i} cx={w-34-i*20} cy={h/2+Math.sin(t*14+i)*4} r={6} fill="#a07ce0"/>):<Say x={w-24} y={h/2+s*.35} s={s} a="start" c={me?'#fff':'#2a0a5c'}>{txt}</Say>}</g></g>:null;
export const PZ=['M0,-19 A19,19 0 1 1 -.1,-19Z','M-17,-17 H17 V17 H-17Z','M0,-20 L20,16 H-20Z'],PC=['#ff4a7c','#ffcf3a','#2ce0c0'];
export const origins:any={
 /** the monster of the films: its picture shrinks onto a cinema screen, the screen is switched off, a question mark lights up and drops. shrinkAt offAt dropAt */
 moviemonster:({l,t,id})=>{const a='mm'+id,H=l.shrinkAt??1.0,O=l.offAt??1.95,D=l.dropAt??3.95,k=go(t,H,.42),o=go(t,O,.16),z=1-.5*k,q=go(t,O+.25,.22),dq=Math.max(0,t-D),lit=(1-o)*k;
  return <S9><defs><LG id={a+'l'} c={[['#c8ff5a',0,.35],['#c8ff5a',1,0]]}/>{blur(a+'s',5)}</defs><rect width={960} height={540} fill="#0a0420"/>{[0,1,2,3].map(i=><rect key={i} x={i<2?-10+i*70:830+(i-2)*70} y={-10} width={62} height={430} fill={i%2?'#5a0c3c':'#7a1048'} opacity={k*(.45+.55*lit)}/>)}<path d="M150,384 H810 L1000,560 H-40Z" fill={sl(a+'l')} opacity={lit}/>
   <g opacity={o>=1?0:1} transform={`translate(480,${270-60*k}) scale(${z*(1+.35*o)},${Math.max(.004,z*(1-o))}) translate(-480,-270)`}>{k>0&&<rect x={-26} y={-26} width={1012} height={592} rx={20} fill="#f4ecff"/>}<svg x={0} y={0} width={960} height={540} viewBox="0 0 960 540" overflow="hidden"><g transform="scale(.75) translate(640,360) scale(6.4)">{minds.beast({l:{},t,id:id+'b'})}</g></svg></g>
   {o>0&&t<O+.5&&<rect x={480-300*(1-go(t,O+.12,.3))} y={207} width={600*(1-go(t,O+.12,.3))} height={6} rx={3} fill="#fff"/>}
   <g opacity={k}>{new Array(9).fill(0).map((_,i)=><g key={i} transform={`translate(${20+i*115},${lin([[H,560],[H+.45,438]],t)+Math.sin(t*2+i)*2})`}><rect x={-46} y={14} width={92} height={120} rx={20} fill="#3a0c50"/><path d="M-26,40 Q-30,-34 0,-34 Q30,-34 26,40Z" fill="#1a0634"/><path d="M-22,-10 Q-20,-34 0,-34 Q20,-34 22,-10" {...LN} stroke="#c8ff5a" strokeWidth={3} opacity={.7*lit}/></g>)}</g>
   {q>0&&<g transform={`translate(480,${215+2600*dq*dq}) scale(${(q<1?q*1.15:1+.15*Math.exp(-(t-O-.47)*9))*(1+.03*Math.sin(t*5))}) rotate(${Math.sin(t*2.4)*5})`}><circle r={200+8*Math.sin(t*4)} fill="#1a7cff" opacity={.14}/><circle r={145+6*Math.sin(t*4+1)} fill="#1a9cff" opacity={.2}/><Say y={92} s={280} c="#7af0ff">؟</Say></g>}</S9>},
};
export const originsColors:any={moviemonster:'#b4f000',firsttalk:'#ffb01e',sametask:'#2a18a0',typepage:'#2ca0ec',digitwall:'#4a18a8'};
