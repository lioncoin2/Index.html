/** CALM PLACES: the same scene, the same people and movement, in a place that is quiet (guide/ORIGINALS.md, "Calm"). Layer switch "calm":true in film.json; without it the full place is drawn.
 A calm place = one ground colour in two or three near tones, two to four LARGE silhouettes, one light, and only the things the sentence needs. The place paints its final colours itself: no "deep" in its scene.
 A place asks useCalm() in its first line and returns its calm picture; a kind reads l.calm to leave out people that do nothing. */
import React from 'react';
export const Calm=React.createContext<any>(null);
export const useCalm=()=>React.useContext(Calm);
const f1=(v:number)=>String(Math.round(v*10)/10);
/** ground run over the whole picture */
export const Field=({id,c}:any)=><><linearGradient id={id+'cf'} x1="0" y1="0" x2="0" y2="1">{c.map((h:string,i:number)=><stop key={i} offset={i/(c.length-1)} stopColor={h}/>)}</linearGradient><rect x={-20} y={-20} width={1320} height={760} fill={`url(#${id}cf)`}/></>;
/** big round light with one wide soft ring */
export const Disc=({x,y,r,c='#ffe45c',h='#ffffff',o=.14}:any)=><g><circle cx={x} cy={y} r={r*1.75} fill={h} opacity={o}/><circle cx={x} cy={y} r={r} fill={c}/></g>;
/** a row of houses as ONE mass; w = lit windows [x,y] */
export const TownMass=({y=470,c,lit='#ffc04c',x0=-900,x1=3400}:any)=>{const H=[190,260,150,300,210,240,140,270];let d=`M${x0},${y}`,w='';let x=x0,i=0;while(x<x1){const h=H[i%8],b=210+30*((i*5)%4);d+=`V${y-h}Q${x+4},${y-h-14} ${x+20},${y-h-14}H${x+b-20}Q${x+b-4},${y-h-14} ${x+b},${y-h}`;if(i%2)w+=`M${x+b/2-20},${y-h+76}a20,20 0 0 1 40,0v44h-40Z`;x+=b;i++}return <g><path d={d+`V${y}Z`} fill={c}/><path d={w} fill={lit}/></g>};
/** one wide hill */
export const Rise=({x=0,y,w,h,c}:any)=><path d={`M${f1(x-w)},900V${y}C${f1(x-w*.5)},${y} ${f1(x-w*.4)},${f1(y-h)} ${x},${f1(y-h)}S${f1(x+w*.5)},${y} ${f1(x+w)},${y}V900Z`} fill={c}/>;
