/** Tools for drawing things. Flat shapes, 3-5 tones, no outlines, light from top left. Radius about 100, centre 0,0. Own designs. */
/* Names that every layer already owns, never use them for something else in a thing: type id x y s r o w depth keys in out idle hits blur sharpAt filter quiet track spots glow glowSize flip color kind sick sickAt sickD cause role change leaves layers items sweep */
import React from 'react';
import {random} from 'remotion';
export const hex=(c:string)=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
/** one colour, other tone: k<0 darker (and cooler), k>0 lighter (and warmer) */
export const tone=(c:string,k:number)=>{const a=hex(c),b=k<0?[22,8,52]:[255,240,214],q=Math.min(1,Math.abs(k));return '#'+a.map((v,i)=>Math.round(v+(b[i]-v)*q).toString(16).padStart(2,'0')).join('')};
export const mix=(a:string,b:string,k:number)=>{const x=hex(a),y=hex(b);return '#'+x.map((v,i)=>Math.round(v+(y[i]-v)*Math.max(0,Math.min(1,k))).toString(16).padStart(2,'0')).join('')};
export const R=(s:any)=>random('o'+s), go=(t:number,a:number,d:number)=>{const k=Math.max(0,Math.min(1,(t-a)/d));return k*k*(3-2*k)};
export const smooth=(p:number[][])=>{const n=p.length,m=(a:number[],b:number[])=>[(a[0]+b[0])/2,(a[1]+b[1])/2];let d='';for(let i=0;i<n;i++){const a=m(p[i],p[(i+1)%n]),c=p[(i+1)%n],b=m(c,p[(i+2)%n]);d+=(i?'':`M${a}`)+`Q${c} ${b}`}return d+'Z'};
/** living edge: n bumps, high hi, breathing */
export const blob=(r:number,id:string,t:number,hi=.08,n=14,sp=1)=>smooth(new Array(n).fill(0).map((_,i)=>{const a=i/n*6.2832,q=r*(1+hi*(R(id+i)*2-1)+hi*.55*Math.sin(t*1.7*sp+R(id+'p'+i)*6.28));return [Math.cos(a)*q,Math.sin(a)*q]}));
/** round thing with 4 tones: body, shade crescent, light, small shine */
export const Ball=({r,c,id,shine=true,x=0,y=0}:any)=><g transform={`translate(${x},${y})`}><clipPath id={id}><circle r={r}/></clipPath><circle r={r} fill={tone(c,-.42)}/><g clipPath={`url(#${id})`}><circle cx={-r*.13} cy={-r*.15} r={r*.93} fill={c}/><circle cx={-r*.3} cy={-r*.34} r={r*.58} fill={tone(c,.16)}/></g>{shine&&<ellipse cx={-r*.42} cy={-r*.48} rx={r*.17} ry={r*.11} fill={tone(c,.7)} transform={`rotate(-40 ${-r*.42} ${-r*.48})`}/>}</g>;
export const blinkK=(t:number,id:string,e=3.4)=>{const u=(t+R(id+'b')*e)%e;return u<.16?Math.max(.06,Math.abs(u-.08)/.08):1};
/** value over time inside a thing: [[t,v],...], measured middle curve */
export const kf=(k:any,t:number,d=0)=>{if(!k||!k.length)return d;if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const u=(t-k[i-1][0])/(k[i][0]-k[i-1][0]);return k[i-1][1]+(k[i][1]-k[i-1][1])*u*u*(3-2*u)}return k[k.length-1][1]};
/** whole picture in stage pixels: use with x:640,y:360,w:1280 */
export const Full=({children}:any)=><g transform="scale(.15625) translate(-640,-360)">{children}</g>;
/** whole TALL picture (720 wide, 1280 high, 0,0 = top left): use with x:360,y:640,w:720 in a film with w 1080, h 1920 */
export const Tall=({children}:any)=><g transform="scale(.2777778) translate(-360,-640)">{children}</g>;
/** time that only runs for `run` seconds after each moment of `at` and then comes to rest in `soft` seconds: give it to sway, camera, idle life, so that the picture rests between two actions (guide/CRAFT.md). Real t stays for the actions and for ONE small living thing */
export const beat=(t:number,at:number[],run=.8,soft=.35)=>{let s=0;const d=1/60;for(let x=0;x<t;x+=d){let v=0;for(const a of at){const u=x-a;if(u>=0)v=Math.max(v,u<.12?u/.12:u<run?1:Math.max(0,1-(u-run)/soft))}s+=v*Math.min(d,t-x)}return s};
/** up-down gradient */
export const LG=({id,c,x=0}:any)=><linearGradient id={id} x1="0" y1="0" x2={x} y2={x?0:1}>{c.map((q:any,i:number)=><stop key={i} offset={Array.isArray(q)?q[1]:i/(c.length-1)} stopColor={Array.isArray(q)?q[0]:q} stopOpacity={Array.isArray(q)?q[2]??1:1}/>)}</linearGradient>;
/** word inside a drawing: right to left with Arabic letters, else left to right (a="start" keeps its right edge either way) */
export const Say=({x=0,y=0,s=30,c='#fff',children,a='middle',w=700,...q}:any)=>{if((globalThis as any).__mute)return null;const T=typeof children==='string'?children:Array.isArray(children)&&children.every((e:any)=>typeof e!=='object')?children.join(''):null,L=!q.direction&&T!==null&&/[A-Za-z]|\d\?/.test(T)&&!/[\u0600-\u06ff]/.test(T);return <text x={x} y={y} fontSize={s} fill={c} textAnchor={L&&a==='start'?'end':L&&a==='end'?'start':a} fontWeight={w} fontFamily="'IBM Plex Sans Arabic'" direction={L?'ltr':'rtl'} {...q}>{children}</text>};
/** tapering limb through two joints */
export const Limb=({p,w,c}:any)=><path d={`M${p[0]} Q${p[1]} ${p[2]}`} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none"/>;
