/** the soft finish round a scene; what it does and why: softdom.ts */
import React from 'react';
import {useVideoConfig} from 'remotion';
import {soften,bloom} from './softdom';
export const Soft=({s,id,children}:any)=>{const box=React.useRef<HTMLDivElement>(null),defs=React.useRef<SVGDefsElement>(null),q=s===true?{}:s,gl=q.glow??1,c=useVideoConfig(),tall=c.height>c.width; // the box is the stage: 1280x720, in a tall film 720x1280
 React.useLayoutEffect(()=>{soften(box.current!,defs.current!,id,q)});
 return <div ref={box} data-w={tall?720:1280} style={{position:'absolute',left:0,top:0,width:tall?720:1280,height:tall?1280:720,overflow:'hidden',filter:gl?`url(#${id}gl)`:undefined}}><svg width="0" height="0" style={{position:'absolute'}}><defs ref={defs}/><g dangerouslySetInnerHTML={{__html:gl?bloom(id+'gl',gl):''}}/></svg>{children}</div>};
