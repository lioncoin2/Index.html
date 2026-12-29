/** BADGE: round sign for a channel picture, an end card or a title. TwoCoin = coin whose left half is a sun that is awake and whose right half a moon that sleeps, one face through both. Reads at 40 px. Own design. */
import React from 'react';
import {soft} from './parts';
const S=Math.sin,C=Math.cos,N=(n:number)=>Array.from({length:n},(_,i)=>i),f=(v:number)=>v.toFixed(1),RD:any={fill:'none',strokeLinecap:'round',strokeLinejoin:'round'};
const ell=(x:number,y:number,a:number,b:number)=>`M${f(x-a)},${f(y)}a${f(a)},${f(b)} 0 1 1 ${f(2*a)},0a${f(a)},${f(b)} 0 1 1 ${f(-2*a)},0Z`;
const STAR='M0,-1Q.1,-.1 1,0Q.1,.1 0,1Q-.1,.1 -1,0Q-.1,-.1 0,-1Z';
const Lin=({id,a,b,c}:any)=><linearGradient id={id} gradientUnits="userSpaceOnUse" x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]}>{c.map((q:any,i:number)=><stop key={i} offset={q[1]} stopColor={q[0]}/>)}</linearGradient>;
/** the two-sided coin round 0,0: left half sun awake, right half moon asleep, one smile; r = radius, tilt = lean */
export const TwoCoin=({id,r=250,tilt=-10}:any)=>{const m=r*.055,sun=(d:string,c:string,s:string)=><><path d={d} transform={`translate(0,${f(m)})`} fill={s}/><path d={d} fill={c}/></>;
 const beam=(g:number,R0:number,R1:number,w:number)=>{const u=[C(g),S(g)];return soft([[u[0]*R0-u[1]*w,u[1]*R0+u[0]*w],[u[0]*R1-u[1]*w*.55,u[1]*R1+u[0]*w*.55],[u[0]*R1+u[1]*w*.55,u[1]*R1-u[0]*w*.55],[u[0]*R0+u[1]*w,u[1]*R0-u[0]*w]],true)};
 return <g transform={`rotate(${tilt})`}>
  {/* thickness */}<Lin id={id+'e'} a={[-r,0]} b={[r,0]} c={[['#ffb42c',0],['#ff6c4c',.45],['#e4389c',.7],['#7c2ce4',1]]}/><path d={ell(0,0,r,r)+ell(r*.05,r*.13,r,r)} fill={`url(#${id}e)`}/>
  <path d={N(15).map(i=>{const g=.12+i/14*2.7;return `M${f(C(g)*r*.985)},${f(S(g)*r*.985)}L${f(C(g)*r*.985+r*.05)},${f(S(g)*r*.985+r*.13)}`}).join('')} {...RD} stroke="#ffc46c" strokeWidth={r*.03} opacity={.5}/>
  <clipPath id={id+'c'}><circle r={r}/></clipPath><clipPath id={id+'L'}><path d={`M${-r-9},${-r-9}H${r*.02}C${r*.2},${-r*.5} ${-r*.2},${r*.45} ${r*.02},${r+9}H${-r-9}Z`}/></clipPath>
  <g clipPath={`url(#${id}c)`}>
   {/* night half */}<Lin id={id+'n'} a={[0,-r]} b={[r*.6,r]} c={[['#7c5cff',0],['#5430dc',.5],['#8c28cc',1]]}/><circle r={r} fill={`url(#${id}n)`}/><Lin id={id+'n2'} a={[0,-r]} b={[r*.4,r]} c={[['#3c1cac',0],['#2c1490',.55],['#5c18a8',1]]}/><circle r={r*.84} fill={`url(#${id}n2)`}/>
   {[[.6,-.42,.1],[.4,-.63,.06],[.71,.02,.055],[.5,.58,.07]].map(([X,Y,z],i)=><path key={i} transform={`translate(${f(X*r)},${f(Y*r)}) scale(${f(z*r)})`} d={STAR} fill="#ffe86c"/>)}
   {/* day half */}<g clipPath={`url(#${id}L)`}><Lin id={id+'d'} a={[-r*.5,-r]} b={[0,r]} c={[['#fff48c',0],['#ffd42c',.45],['#ffa02c',1]]}/><circle r={r} fill={`url(#${id}d)`}/><Lin id={id+'d2'} a={[-r*.4,-r]} b={[0,r]} c={[['#ff7c34',0],['#ff9c30',.5],['#ff6c64',1]]}/><circle r={r*.84} fill={`url(#${id}d2)`}/>
    {sun(N(5).map(i=>beam(Math.PI*.6+i*Math.PI*.2,r*.66,r*(i%2?.8:.78),r*.075)).join(''),'#fff07c','#f4504c')}</g>
   {/* the face in both */}{sun(ell(0,0,r*.6,r*.6),'#c8b8ff','#1c0c74')}<path d={ell(r*.33,-r*.3,r*.07,r*.06)+ell(r*.2,-r*.45,r*.035,r*.03)} fill="#a48cf4"/><g clipPath={`url(#${id}L)`}><Lin id={id+'fa'} a={[-r*.3,-r*.5]} b={[0,r*.5]} c={[['#fff89c',0],['#ffd83c',.55],['#ffb02c',1]]}/><circle r={r*.6} cy={m} fill="#f4504c"/><circle r={r*.6} fill={`url(#${id}fa)`}/></g>
   <g transform="scale(1.16)">{/* cheeks, eyes, one smile */}<ellipse cx={-r*.33} cy={r*.13} rx={r*.09} ry={r*.065} fill="#ff7c5c" opacity={.85}/><ellipse cx={r*.33} cy={r*.13} rx={r*.09} ry={r*.065} fill="#f46cc8" opacity={.75}/>
   <ellipse cx={-r*.2} cy={-r*.09} rx={r*.13} ry={r*.16} fill="#ffffff"/><ellipse cx={-r*.165} cy={-r*.075} rx={r*.075} ry={r*.105} fill="#2c1080"/><circle cx={-r*.19} cy={-r*.125} r={r*.034} fill="#ffffff"/>
   <path d={`M${f(-r*.33)},${f(-r*.32)}Q${f(-r*.2)},${f(-r*.4)} ${f(-r*.08)},${f(-r*.31)}`} {...RD} stroke="#e8483c" strokeWidth={r*.045}/>
   <path d={`M${f(r*.09)},${f(-r*.07)}Q${f(r*.2)},${f(r*.03)} ${f(r*.32)},${f(-r*.08)}`} {...RD} stroke="#2c1080" strokeWidth={r*.05}/>
   <path d={`M${f(-r*.2)},${f(r*.16)}Q${f(-r*.02)},${f(r*.37)} ${f(r*.2)},${f(r*.15)}`} {...RD} stroke="#2c1080" strokeWidth={r*.055}/>
   </g>{/* light on the rim */}<path d={`M${f(C(3.5)*r*.92)},${f(S(3.5)*r*.92)}A${f(r*.92)},${f(r*.92)} 0 0 1 ${f(C(4.15)*r*.92)},${f(S(4.15)*r*.92)}`} {...RD} stroke="#fff" strokeWidth={r*.06}/><path d={`M${f(C(4.32)*r*.92)},${f(S(4.32)*r*.92)}l.1,0`} {...RD} stroke="#fff" strokeWidth={r*.06}/><path d={`M${f(C(-.5)*r*.92)},${f(S(-.5)*r*.92)}A${f(r*.92)},${f(r*.92)} 0 0 1 ${f(C(.25)*r*.92)},${f(S(.25)*r*.92)}`} {...RD} stroke="#5cf0ff" strokeWidth={r*.045} opacity={.9}/>
  </g></g>};
