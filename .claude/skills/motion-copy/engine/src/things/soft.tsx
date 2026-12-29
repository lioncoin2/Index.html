/** the soft finish round a scene; what it does and why: softdom.ts */
import React from 'react';
import {soften,bloom} from './softdom';
export const Soft=({s,id,children}:any)=>{const box=React.useRef<HTMLDivElement>(null),defs=React.useRef<SVGDefsElement>(null),q=s===true?{}:s,gl=q.glow??1;
 React.useLayoutEffect(()=>{soften(box.current!,defs.current!,id,q)});
 return <div ref={box} style={{position:'absolute',left:0,top:0,width:1280,height:720,overflow:'hidden',filter:gl?`url(#${id}gl)`:undefined}}><svg width="0" height="0" style={{position:'absolute'}}><defs ref={defs}/><g dangerouslySetInnerHTML={{__html:gl?bloom(id+'gl',gl):''}}/></svg>{children}</div>};
