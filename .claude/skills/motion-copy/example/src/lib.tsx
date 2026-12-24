import React from 'react';
import {AbsoluteFill, useCurrentFrame, interpolate, spring, random, Easing} from 'remotion';
export const FPS=30, W=1280, H=720, F='IBM Plex Sans Arabic';
const cl={extrapolateLeft:'clamp' as const, extrapolateRight:'clamp' as const};
export const ip=(f:number,a:number,b:number,x=0,y=1)=>interpolate(f,[a,b],[x,y],cl);
export const ease=(f:number,a:number,b:number,x=0,y=1)=>interpolate(f,[a,b],[x,y],{...cl,easing:Easing.inOut(Easing.cubic)});
export const pop=(f:number,d=0)=>spring({frame:f-d,fps:FPS,config:{damping:11}});
export const Svg=({children,style}:any)=><svg width={W} height={H} viewBox="0 0 1280 720" style={{position:'absolute',...style}}>{children}</svg>;
/** radial background + soft smoke clouds + drifting specks */
export const Bg=({a,b,cx='50%',cy='45%',clouds=true,stars=30}:any)=>{const f=useCurrentFrame();return <>
 <AbsoluteFill style={{background:`radial-gradient(circle at ${cx} ${cy}, ${a}, ${b} 75%)`}}/>
 <Svg>{clouds&&new Array(5).fill(0).map((_,i)=>{const x=random('cx'+i)*1280+Math.sin(f/70+i)*30,y=random('cy'+i)*720;return <g key={i} fill="#fff" opacity=".035" transform={`translate(${x},${y})`}><circle r="90"/><circle cx="80" cy="20" r="70"/><circle cx="-85" cy="30" r="60"/><circle cx="20" cy="50" r="80"/></g>})}
 {new Array(stars).fill(0).map((_,i)=><circle key={i} cx={(random('x'+i)*1280+f*(0.15+random('s'+i)*0.4))%1280} cy={random('y'+i)*720+Math.sin(f/40+i)*10} r={1+random('q'+i)*2.5} fill="#fff" opacity={.45}/>)}</Svg></>};
/** ORIGINAL villain: one-eyed horned smoke wraith. Centre of head = (x,y); about 520 wide, 560 tall at s=1. look: -1..1 eye direction; open: mouth 0..1; reach: claws toward viewer 0..1 */
export const Beast=({x,y,s=1,o=1,open=0,look=0,reach=0,rot=0,eyesOnly=false}:any)=>{const f=useCurrentFrame();const b=Math.sin(f/18)*10;const blink=f%97<4?0.1:1;
 const eye=<g transform={`translate(0,-30) scale(1,${blink})`}><ellipse rx="64" ry="50" fill="#ffd447"/><ellipse rx="64" ry="50" fill="none" stroke="#ff7a2e" strokeWidth="7"/><ellipse cx={look*24} rx="13" ry="42" fill="#1d0522"/><circle cx={look*24-12} cy="-18" r="7" fill="#fff"/></g>;
 return <g transform={`translate(${x},${y+b}) rotate(${rot}) scale(${s})`} opacity={o}>
  <circle cy="-20" r="270" fill="#ff2e4d" opacity=".07"/><circle cy="-20" r="200" fill="#ff2e4d" opacity=".09"/>
  {eyesOnly?eye:<>
  {[[-150,60,85,'#1b0a35'],[150,60,85,'#1b0a35'],[-100,150,95,'#220c40'],[105,155,90,'#220c40'],[0,185,110,'#1b0a35'],[-40,255,62,'#1b0a35'],[30,310,38,'#1b0a35'],[-5,350,20,'#1b0a35']].map(([px,py,r,c]:any,i)=><circle key={i} cx={px+Math.sin(f/13+i*1.7)*(6+i*2)} cy={py+Math.cos(f/17+i)*6} r={r} fill={c}/>)}
  {[-1,1].map(k=><g key={k} transform={`scale(${k},1)`}>
    <path d="M85,-120 C190,-140 260,-210 215,-300 C205,-225 140,-205 60,-160Z" fill="#c8173f"/><path d="M95,-135 C175,-155 235,-205 215,-300 C195,-232 135,-210 70,-165Z" fill="#ff4a5f"/>
    <path d="M140,-40 C200,-70 215,-110 250,-120 C240,-80 225,-40 160,0Z" fill="#8c1f66"/>
    <g transform={`rotate(${Math.sin(f/20+k)*7-reach*18} 120 60) scale(${1+reach*.25})`}><path d="M120,50 C230,20 300,60 285,140" stroke="#2c0f52" strokeWidth="44" fill="none" strokeLinecap="round"/><circle cx="285" cy="142" r="34" fill="#4a1a70"/>
    {[0,1,2,3].map(i=><path key={i} d={`M${258+i*18},${150+(i%3==0?-6:6)} q${(i-1)*14},40 ${(i-2)*6},${72+Math.sin(f/9+i)*5} q${-4-(i-1)*6},-34 -18,-64Z`} fill="#ff3d5a"/>)}</g></g>)}
  <path d="M-160,-20 C-165,-145 -75,-180 0,-180 C75,-180 165,-145 160,-20 C158,85 95,150 0,155 C-95,150 -158,85 -160,-20Z" fill="#3a1262"/>
  <path d="M-140,-35 C-140,-135 -70,-165 0,-165 C65,-165 135,-135 135,-45 C120,45 70,120 -10,128 C-95,118 -140,60 -140,-35Z" fill="#55207f"/>
  {[[-105,-85,16],[-70,-125,9],[100,-95,12],[118,-55,7]].map(([px,py,r],i)=><circle key={i} cx={px} cy={py} r={r} fill="#8a3fb0" opacity=".7"/>)}
  <path d="M-105,-75 Q0,-135 105,-75 Q0,-105 -105,-75Z" fill="#240a40"/>
  <circle cy="-30" r="88" fill="#ff2e4d" opacity=".3"/>{eye}
  <path d={`M-100,55 Q0,${108+open*110} 100,55 Q0,${80+open*6} -100,55Z`} fill="#14031f"/>
  {[-70,-38,-6,26,58].map((t,i)=><path key={i} d={`M${t},${66+(2-Math.abs(i-2))*7} l9,${24+(i%2)*10} l11,${-24-(i%2)*10}Z`} fill="#ffe9b0"/>)}
  </>}</g>};
/** tiny flat person; feet at (x,y+28*s) */
export const Person=({x,y,c,s=1,skin='#c98a6a'}:any)=><g transform={`translate(${x},${y}) scale(${s})`}><circle cy="-30" r="11" fill={skin}/><path d="M-14,8 V-8 Q0,-22 14,-8 V8Z" fill={c}/><path d="M-11,8h9v20h-9zM2,8h9v20h-9z" fill="#2a2150"/></g>;
export const Virus=({x,y,s=1,red=1,face=true}:any)=>{const f=useCurrentFrame();return <g transform={`translate(${x},${y}) scale(${s})`}>
 <circle r="185" fill="#ff2e4d" opacity={.14*red}/><circle r="160" fill="#ff2e4d" opacity={.16*red}/>
 <g transform={`rotate(${f/3})`}>{new Array(18).fill(0).map((_,i)=><g key={i} transform={`rotate(${i*20})`}><rect x="-4" y="-142" width="8" height="42" fill="#7b3fb5"/><circle cy="-144" r="13" fill={i%2?'#ff3d5a':'#b45cff'}/></g>)}</g>
 <circle r="108" fill="#4a1a70"/><circle r="90" fill="#6b2480"/>{face?<><ellipse cy="-12" rx="34" ry="27" fill="#ffd447"/><ellipse cy="-12" rx="7" ry="23" fill="#1d0522"/><path d="M-50,36 Q0,78 50,36 Q0,52 -50,36Z" fill="#14031f"/></>:<path d="M-42,-30 L40,0 L-42,30 Q-15,0 -42,-30Z" fill="#ffd447"/>}</g>};
/** Arabic label box; x,y = centre */
export const Tag=({x,y,children,c='#e3264a',s=30,d=0,out}:any)=>{const f=useCurrentFrame();return <div style={{position:'absolute',left:x,top:y,opacity:out?ip(f,out,out+6,1,0):1,transform:`translate(-50%,-50%) scale(${pop(f,d)})`,background:c,color:'#fff',font:`700 ${s}px ${F}`,padding:'5px 22px',borderRadius:8,direction:'rtl',whiteSpace:'nowrap',border:'3px solid #ffffff33'}}>{children}</div>};
/** bottom narration caption */
export const Cap=({children,d=0,out}:any)=><Tag x={640} y={672} c="#0b0518d9" s={32} d={d} out={out}>{children}</Tag>;
