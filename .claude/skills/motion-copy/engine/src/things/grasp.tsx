/** STORE OF PIECES: hands that do one readable thing (seen in the studied figures: one mass, blunt lobes, no nails, no wrinkles, no knuckle lights). One closed outline per pose, 2-3 short cuts, the thumb always clearly opposite.
 * Hand2 props
 *  id    own name (needed for the clip)             t   seconds, small life: fingers of a loose hand breathe
 *  x,y   the WRIST (origin)                         a   direction of the forearm in degrees, elbow -> wrist (`dirOf(elbow, wrist)`)
 *  b     bend at the wrist, added to a              f   1 | -1: side of the thumb. a=0, f=1: hand points right, thumb up
 *  size  pixels from wrist to finger tips = chin to brow of the same person; the wrist is .26 of it, the palm .56
 *  pose  'raise' palm seen, fingers nearly closed | 'wave' the same, spread | 'open' flat hand from the side, palm to where the thumb points (warmth, "stop") | 'rest' | 'point' | 'pinch'
 *        'round' holds a ball of radius r (pixels), middle at ballAt(..) | 'stick' fist, a bar runs THROUGH it square to the hand, middle at stickAt(..) | 'torch' fist, the bar stands up in line with the hand (torch, light stick, flag), middle at stickAt(..) | 'edge' plate, book, board between thumb and fingers, edge at .5 of the size
 *  o     0-1 how far the fingers are open (late after the arm: go(t, a+.12, .25))      lag  degrees the finger tips trail behind when the wrist swings (minus the speed)
 *  part  'back' = what lies behind the held thing, 'front' = what closes over it. Draw back, thing, front. Without part: both
 *  wr    length of the bare wrist behind x,y, default 24; 6 when a cuff sits there and the hand is bent
 *  rim   width of the light edge in c[0], .. 3 (0 = none)      back 1 = we see the back of the hand (no line of the palm)
 *  c     [light, skin, shade]                       l   way to the light on the stage, default [-.6,-.8]
 * Example: spoon that stirs, stick from P to Q, fist at the place G, elbow E:
 *   const h=dirOf(P,Q)-90, w=wristOf(G,h,140);
 *   <Arm2 id="a" a={shoulder} e={elbowOf(shoulder,w,150,160)} b={w} c={sleeve}/>  <Hand2 part="back" id="h" x={w[0]} y={w[1]} a={h} size={140} pose="stick" c={skin}/>  <path d={`M${P}L${Q}`}/>  <Hand2 part="front" .../>
 */
import React from 'react';
import {mix,R} from './kit';
import {soft,RD} from './parts';
const S=Math.sin,C=Math.cos,D2=Math.PI/180,cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v));
/** direction from p to q in degrees */
export const dirOf=(p:number[],q:number[])=>Math.atan2(q[1]-p[1],q[0]-p[0])/D2;
/** wrist of a fist whose middle (the held stick) is at G; h = direction of the hand */
export const wristOf=(G:number[],h:number,size:number,d=.5)=>[G[0]-C(h*D2)*size*d,G[1]-S(h*D2)*size*d];
/** middle of the stick, of the ball */
export const stickAt=(w:number[],h:number,size:number)=>[w[0]+C(h*D2)*size*.5,w[1]+S(h*D2)*size*.5];
export const ballAt=(w:number[],h:number,size:number,r:number)=>[w[0]+C(h*D2)*(size*.3+r*.94),w[1]+S(h*D2)*(size*.3+r*.94)];
/** elbow of an arm: shoulder p, wrist q, two lengths, side it bends to */
export const elbowOf=(p:number[],q:number[],l1:number,l2:number,s=1)=>{const x=q[0]-p[0],y=q[1]-p[1],d=cl(Math.hypot(x,y),Math.abs(l1-l2)+.01,l1+l2-.01),v=Math.atan2(y,x)-s*Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));return [p[0]+C(v)*l1,p[1]+S(v)*l1]};
/** a finger as a piece of outline, from its +y side over the tip to its -y side: [x,y of the root, angle, length, half width, curl] */
const lobe=([x,y,a,L,w,q=0]:number[])=>{const u=[C(a*D2),S(a*D2)],v=[C((a+q)*D2),S((a+q)*D2)],m=[x+u[0]*L*.5,y+u[1]*L*.5],e=[m[0]+v[0]*(L*.5-w),m[1]+v[1]*(L*.5-w)],h=(a+q*.5)*D2,P:number[][]=[[m[0]-S(h)*w,m[1]+C(h)*w]];for(const g of [90,45,0,-45,-90]){const z=(a+q+g)*D2;P.push([e[0]+C(z)*w,e[1]+S(z)*w])}P.push([m[0]+S(h)*w,m[1]-C(h)*w]);return P};
/** one form in three flat opaque tones that follow its outline: c=[light, body, shade]; l = way to the light, g = width of the shade, rim = width of the light edge (0 = none). e = the same outline made longer where the form goes on (no shade at that end) */
export const Shaded=({id,d,e=d,c,l=[-.6,-.8],g=8,rim=0,children}:any)=>{const m=Math.hypot(l[0],l[1])||1,x=l[0]/m,y=l[1]/m,T=(q:number)=>`translate(${(x*q).toFixed(2)},${(y*q).toFixed(2)})`;return <g><clipPath id={id+'d'}><path d={d}/></clipPath><g clipPath={`url(#${id}d)`}><path d={d} fill={c[2]}/>{rim>0?<><clipPath id={id+'e'}><path d={e} transform={T(g)}/></clipPath><g clipPath={`url(#${id}e)`}><path d={d} fill={c[0]}/><path d={e} fill={c[1]} transform={T(-rim)}/></g></>:<path d={e} fill={c[1]} transform={T(g)}/>}{children}</g></g>};
/** outline of one bone with flesh on it: from p to q, half widths at p, at a third of the way, at q */
const bone=(p:number[],q:number[],u:number,m:number,w:number)=>{const L=Math.hypot(q[0]-p[0],q[1]-p[1])||1,x=(q[0]-p[0])/L,y=(q[1]-p[1])/L,at=(s:number,h:number)=>[p[0]+x*L*s-y*h,p[1]+y*L*s+x*h];return soft([at(0,-u),at(.34,-m),at(1,-w),[q[0]+x*w*.7-y*-w*.7,q[1]+y*w*.7+x*-w*.7],[q[0]+x*w,q[1]+y*w],[q[0]+x*w*.7-y*w*.7,q[1]+y*w*.7+x*w*.7],at(1,w),at(.34,m),at(0,u),[p[0]-x*u*.7-y*u*.7,p[1]-y*u*.7+x*u*.7],[p[0]-x*u,p[1]-y*u],[p[0]-x*u*.7+y*u*.7,p[1]-y*u*.7-x*u*.7]],true)};
/** arm with a real corner: shoulder a, elbow e, wrist b, half widths w there; c=[light, body, shade]; short fold inside the elbow */
export const Arm2=({id,a,e,b,w=[40,32,22],c,l,g=9,rim=0,fold=1}:any)=>{const d=bone(a,e,w[0],w[0]*.5+w[1]*.56,w[1])+bone(e,b,w[1],w[1]*1.06,w[2]),L1=Math.hypot(a[0]-e[0],a[1]-e[1])||1,L2=Math.hypot(b[0]-e[0],b[1]-e[1])||1,v=[(a[0]-e[0])/L1+(b[0]-e[0])/L2,(a[1]-e[1])/L1+(b[1]-e[1])/L2],m=Math.hypot(v[0],v[1])||1,n=[v[0]/m,v[1]/m],q=w[1]*Math.min(2.3,1.04/Math.max(.2,Math.sqrt(Math.max(0,1-m*m/4))));return <g><Shaded id={id} d={d} c={c} l={l} g={g} rim={rim}/>{fold>0&&m>.35&&<path d={`M${e[0]+n[0]*q},${e[1]+n[1]*q} L${e[0]+n[0]*(q-w[1]*.75)},${e[1]+n[1]*(q-w[1]*.75)}`} {...RD} stroke={c[2]} strokeWidth={Math.max(2,w[1]*.13)}/>}</g>};
type Pose={F:number[][],T:number[],web:number,cut?:string,over?:boolean};
const PALM=[[-24,13],[-6,12.6],[6,14.5],[17,24],[34,29]],HEEL=[[17,-23],[6,-14.5],[-6,-12.6],[-24,-13]];
/** loose poses: four fingers from the far side to the pointing finger, thumb, all in hundredths of the size; web = how deep the gaps go (0 = to the root) */
const LOOSE:{[k:string]:Pose}={
 raise:{web:.2,F:[[44,21,15,45,7.3],[48,7.5,5.5,54,7.8],[49,-6.5,-3.5,56,7.8],[46,-20,-13,50,7.7]],T:[28,-15,-46,44,9.6,16],cut:'M31,-12 C39,-7 42,3 37,13'},
 wave:{web:.24,F:[[45,20,25,43,7.6],[49,7,9,52,8.1],[50,-7,-7,53,8.1],[45,-20,-23,48,8]],T:[28,-15,-62,44,9.6,10],cut:'M31,-12 C39,-7 42,3 37,13'},
 /** hanging hand of the NEAR arm: we see its back, thumb at the edge that looks where the person looks (f=1). `rest` = the FAR hand, palm side, thumb lies across */
 hang:{web:.5,F:[[43,19,14,32,8.4,16],[49,7,9,38,8.8,16],[50,-6,6,39,8.8,16],[46,-17.5,3,35,8.4,16]],T:[20,-14,-33,42,9.4,34],over:true},
 rest:{web:.72,over:true,F:[[48,19.5,12,31,8.4,26],[52,6.5,9,40,8.8,26],[53,-6.5,6,42,8.8,26],[50,-19,4,37,8.6,26]],T:[27,-14,-18,38,9.2,22]},
};
/** closed outline of a loose hand */
const outline=(p:Pose,o:number,lag:number,sway:(i:number)=>number)=>{const k=.5+.5*o,F=p.F.map(([x,y,a,L,w,q=0],i)=>[x,y,a*(.35+.65*o)+lag*.45+sway(i),L*k,w,q+lag*.8+(1-o)*30]),P=[...PALM];F.forEach((q,i)=>{P.push(...lobe(q));const n=F[i+1];if(n){const z=((q[2]+n[2]+(q[5]+n[5])*p.web*.5)/2)*D2,d=Math.min(q[3],n[3])*p.web;P.push([(q[0]+n[0])/2+C(z)*d,(q[1]+n[1])/2+S(z)*d])}});const T=[...p.T];T[2]+=lag*.3+(1-o)*30;T[5]=(T[5]||0)+(1-o)*20;P.push([44,-28+(1-o)*2],...(p.over?[]:lobe(T)),...HEEL);return P};
export const Hand2=({id,t=0,x=0,y=0,a=0,b=0,f=1,size=100,pose='rest',part,o=1,lag=0,r=0,c,l=[-.6,-.8],cut=4.2,rim=0,back=0,wr=24}:any)=>{
 const h=a+b,k=size/100,z=-h*D2,lx=l[0]*C(z)-l[1]*S(z),ly=(l[0]*S(z)+l[1]*C(z))*f,br=(i:number)=>1.3*S(t*1.9+i*.8+R(id)*6),sk=c[1],sh=c[2],ln=mix(c[1],c[2],.75);
 /** the mass from its points and a flat shade on the side away from the light; the wrist end stays open. over: contact shade it throws on what lies under it */
 const M=(n:string,Q:number[][],q=1,g=6.5,sd=.85,over?:string)=>{const P=Q.map(p=>p[0]===-24?[-wr,p[1]]:p[0]===-6?[Math.max(-6,-wr*.4),p[1]]:p),d=soft(P,true),e=soft(Q.map(p=>p[0]===-24?[-90,p[1]]:p),true);return <g key={n}>{over&&<g clipPath={`url(#${id+over}d)`}><path d={d} transform="translate(3.4,4.6)" fill={sh}/></g>}<Shaded id={id+n} d={d} e={e} c={[mix(c[0],sh,1-q),mix(sk,sh,1-q),mix(sk,sh,sd>0?.85:0)]} l={[lx,ly]} g={g} rim={over?0:rim*q}/></g>},
 K=(d:string,w=cut)=><path key="k" d={d} {...RD} stroke={ln} strokeWidth={w}/>;
 const B:any[]=[],V:any[]=[];
 if(LOOSE[pose]){const p=LOOSE[pose],hg=pose==='hang';if(hg)V.push(M('h',[[2,-12],...lobe([12,-17,-30+(1-o)*8+lag*.3,49,10,34]).reverse(),[24,-6]],1,5));V.push(M('m',outline(p,o,lag,br)),o<.6&&K('M56,-13 L43,-12 M59,1 L45,1 M56,14 L44,13'),p.cut&&!back&&o>.6&&K(p.cut),p.over&&!hg&&M('u',[[14,-20],[24,-22],...lobe([26,-13,3+lag*.3+(1-o)*20,38,9,0]).reverse(),[22,-1]],1,5,0,'m'))}
 else if(pose==='open'){/* from the side: one flat mass of fingers that bends back a little, thumb free before the palm */
  const e=-6+(1-o)*34+lag*.6,q=e*.5+br(0)*.6,A=lobe([49,11,3+q,43,8.6,e]),Z=lobe([50,-4,1+q,50,8.8,e]);
  V.push(M('m',[[-24,13],[-6,12.6],[6,15],[20,22],[44,21],...A.slice(0,5),[(A[5][0]+Z[1][0])/2-2,(A[5][1]+Z[1][1])/2],...Z.slice(2),[44,-12],...lobe([27,-11,-44+e*.4,37,9.4,20]),[14,-19],[6,-14.5],[-6,-12.6],[-24,-13]]),K(`M${A[5][0]-3},${(A[5][1]+Z[1][1])/2} L${A[5][0]-22},${(A[5][1]+Z[1][1])/2-1}`))}
 else if(pose==='point'){V.push(M('m',[[-24,13],[-6,12.6],[6,14.5],[17,24],[36,29],[54,28],[63,22],[61,14],[66,8],[64,0],[58,-6],...lobe([54,-16,-4+lag*.3+br(1)*.5,46,8.8,2]),[42,-27],[18,-23],[6,-14.5],[-6,-12.6],[-24,-13]]),K('M60,14 L46,14.6'),M('u',[[14,-17],[26,-20],...lobe([26,-12,16,34,8.8,20]).reverse(),[16,0]],1,5,.0,'m'))}
 else if(pose==='pinch'){V.push(M('m',[[-24,13],[-6,12.6],[6,14.5],[17,24],[38,28],...lobe([49,20,30+br(0),32,8.2,-10]),[59,20],...lobe([54,8,16+br(1),40,8.7,-10]),[65,3],...lobe([55,-6,-10+3*o,44,8.8,-34+4*o]),[55,-20],...lobe([26,-15,-54+8*o,50,9.2,62-4*o]),[15,-21],[6,-14.5],[-6,-12.6],[-24,-13]]))}
 else if(pose==='stick'){/* seen from the palm side: palm behind the bar, four fingers come round it, the thumb lies over them */
  B.push(M('n',[[-24,13],[-6,12.6],[6,15],[16,25],[34,31],[54,29],[63,16],[63,-16],[54,-29],[34,-31],[16,-25],[6,-14.5],[-6,-12.6],[-24,-13]]));
  const Y=[-23,-7.6,7.6,22],E=[70,75,74,67],I=[36,34,34,37];
  V.push(M('m',[[I[0]+4,-31],[56,-31.5],[67,-29],[E[0],-22],[E[0]+.6,-15.4],[E[1],-8],[E[1]-.6,0],[E[2],8],[E[2]-3,15.4],[E[3],22],[E[3]-4,29],[56,31],[I[3]+4,30],[I[3]-1,22],[I[2],8],[I[1],-8],[I[0]-1,-22]]),K('M69,-15 L56,-15.4 M73,0 L52,0 M69,14.8 L52,14.8'),
   M('u',[[10,-17],[18,-25],[30,-32],[43,-31],...lobe([40,-20,22,27,9.2,16]).reverse(),[38,-10],[30,-8],[20,0]],1,5,.0,'m'))}
 else if(pose==='torch'){/* bar in line with the arm: fingers lie one above the other across it, thumb over them */
  if(back)B.push(M('h',[[4,-12],...lobe([16,-21,-4+lag*.3,50,9.4,10]).reverse(),[24,-8]],1,5));
  B.push(M('n',[[-24,13],[-6,12.6],[6,15],[15,24],[34,28],[60,27],[73,20],[76,2],[72,-18],[58,-25],[34,-26],[15,-22],[6,-14.5],[-6,-12.6],[-24,-13]]));
  V.push(M('m',[[17,14],[18,24],[25,28.5],[31,26.6],[38,30],[45,27.6],[52,30],[59,27],[66,28],[74,24],[76.5,12],[76,-6],[73,-17],[66,-21],[52,-23],[38,-23],[24,-21],[18,-10]]),K('M31,27 L31.6,10 M45,28 L45.4,8 M59,27.4 L59,12'),
   !back&&M('u',[[4,-14],[14,-23],[26,-26],...lobe([26,-15,15,43,9.4,8]).reverse(),[26,-2],[14,2]],1,5,0,'m'))}
 else if(pose==='round'){/* ball of radius r: palm and far fingers behind it, near fingers and thumb close from both sides */
  const q=r/k,cx=30+q*.94,arc=(A:number[],w:number[],R0:number)=>{const n=A.length,O=A.map((v,i)=>[cx+C(v*D2)*(R0+w[i]),S(v*D2)*(R0+w[i])]),I=A.map((v,i)=>[cx+C(v*D2)*(R0-w[i]),S(v*D2)*(R0-w[i])]),e=A[n-1],s=Math.sign(A[n-1]-A[0]);return [...O,[cx+C(e*D2)*R0+C((e+90*s)*D2)*w[n-1],S(e*D2)*R0+S((e+90*s)*D2)*w[n-1]],...I.reverse()]};
  B.push(M('n',[[-24,13],[-6,12.6],[6,15],[20,20],...arc([165,135,105,78-20*(1-o)],[10,11,10,8.4],q+1),[cx,0],[24,-16],[6,-14.5],[-6,-12.6],[-24,-13]],.8));
  V.push(M('m',[[-24,13],[-6,12.6],[6,15],[15,21],[26,28],...lobe([30,20,52-10*(1-o),q*.98+8,8.6,-46]),[38,15],...lobe([32,8,28,q*1.12+10,8.8,-30]),[38,-2],...lobe([30,-8,-46+8*(1-o),q*.9+12,9.2,36]),[15,-20],[6,-14.5],[-6,-12.6],[-24,-13]]))}
 else {/* edge: fingers behind the plate, thumb and ball of the hand before it */
  B.push(M('n',[[-24,13],[-6,12.6],[6,15],[22,24],[40,29],...lobe([48,20,6,34,8.2,4]),[60,14],...lobe([52,7,2,44,8.7,2]),[64,0],...lobe([53,-7,-2,46,8.8,0]),[60,-14],...lobe([50,-20,-7,40,8.6,0]),[30,-27],[6,-14.5],[-6,-12.6],[-24,-13]],.8));
  V.push(M('m',[[-24,13],[-6,12.6],[6,15],[17,23],[36,25],[45,16],[42,4],...lobe([30,-6,-14+br(0)*.4,46,9.4,6]),[20,-21],[6,-14.5],[-6,-12.6],[-24,-13]]))}
 return <g transform={`translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${h.toFixed(2)}) scale(${k.toFixed(4)},${(k*f).toFixed(4)})`}>{part!=='front'&&B}{part!=='back'&&V}</g>};
/** end of a sleeve across the wrist; a = direction of the forearm */
export const Cuff2=({x,y,a=0,w=30,h=18,c}:any)=><rect x={-h/2} y={-w} width={h} height={2*w} rx={h*.45} fill={c} transform={`translate(${x},${y}) rotate(${a})`}/>;
/** plain face three quarters, looks left (f=-1 right), about 200 wide and 236 high, same skull as Face34 so hats and hair fit; draw hair over it. Eyes OPEN (.19 of the head), coloured iris with a light, straight brow bars, nose = one soft dot, small mouth. Shade is a thin opaque edge along the back of the head, never over an eye.
 * c=[light, skin, shade, dark] · look -10..10 · open 1 = awake, 1.2 = awe, .5 = doubt or tired · brow=[tilt, lift, tilt, lift] of the far and the near brow · mouth 'smile' | 'grin' | 'shout' | 'o' | 'flat' · eye = iris · glint = second light in the eye (flame, lamp) · rim = light edge on the front of the face · tone=[light front, shade behind the near eye] = the approved cut look in three hard opaque tones (front may be undefined) · bt = shifts the blink (v 2.95-3.1 of 3.2 s) */
export const FlatFace=({id,t,k=1,f=1,c,look=[-4,0],open=1,brow=[-2,0,3,0],mouth='smile',eye='#2c6c9c',glint,hair,ear=1,rim=0,tone,bt}:any)=>{const v=((t+(bt??R(id+'bl')*2.4))%3.2+3.2)%3.2,bl=(q:number)=>v>2.95&&v<3.1?q:1,sh=tone?.[1]||mix(c[1],c[2],.5),D='M-104,-40 C-100,-110 -40,-124 20,-116 C84,-106 104,-50 96,14 C88,80 40,112 -8,112 C-64,112 -94,76 -102,30 C-107,12 -108,-14 -104,-40Z';
 const E=(n:string,x:number,y:number,rx:number,ry:number,o:number)=>{const u=ry*1.33*o,d=ry*1.33*Math.min(1,.35+.65*o),top=`C${x-rx*.94},${y-u} ${x+rx*.94},${y-u} ${x+rx},${y}`,lo=Math.min(1,.2+o),ix=x+look[0]*rx*.045,iy=y+look[1]*ry*.03+ry*.05,r=ry*.64;return <g key={n}><clipPath id={id+n}><path d={`M${x-rx},${y} ${top} C${x+rx*.94},${y+d*lo} ${x-rx*.94},${y+d*lo} ${x-rx},${y}Z`}/></clipPath><g clipPath={`url(#${id+n})`}><path d={`M${x-40},${y-50}h80v100h-80Z`} fill="#fffaf2"/><ellipse cx={ix} cy={iy} rx={r*.92} ry={r} fill={eye}/><ellipse cx={ix} cy={iy} rx={r*.5} ry={r*.56} fill={c[3]}/><circle cx={ix+r*.34} cy={iy-r*.4} r={r*.27} fill="#fffaf2"/>{glint&&<path d={`M${ix-r*.62},${iy+r*.55} Q${ix-r*.7},${iy+r*.05} ${ix-r*.3},${iy-r*.3} Q${ix-r*.05},${iy+r*.1} ${ix-r*.1},${iy+r*.55}Z`} fill={glint}/>}</g><path d={`M${x-rx-1},${y} ${top}`} {...RD} stroke={c[3]} strokeWidth={6}/></g>};
 const Br=(x:number,y:number,L:number,a:number,w:number)=><path d={`M${x-C(a*D2)*L},${y-S(a*D2)*L} L${x+C(a*D2)*L},${y+S(a*D2)*L}`} {...RD} stroke={hair||c[3]} strokeWidth={w}/>;
 return <g transform={`scale(${k*f},${k})`}><clipPath id={id+'sk'}><path d={D}/></clipPath>{ear>0&&<path d="M74,8 C80,-14 116,-10 116,20 C116,48 86,56 76,38Z" fill={sh}/>}<g clipPath={`url(#${id+'sk'})`}>{tone?<><clipPath id={id+'sr'}><path d={D} transform={`translate(${rim},${rim*.2})`}/></clipPath><path d={D} fill={rim?c[0]:c[1]}/><g clipPath={`url(#${id+'sr'})`}><path d="M-140,-140 H140 V140 H-140Z" fill={c[1]}/>{tone[0]&&<path d="M-140,-140 H-22 C-44,-70 -38,-10 -26,30 C-22,64 -34,96 -56,130 H-140Z" fill={tone[0]}/>}<path d="M34,-140 C56,-70 58,0 46,40 C36,74 14,100 -20,130 H140 V-140Z" fill={sh}/></g></>:<><path d={D} fill={sh}/><path d={D} fill={rim?c[0]:c[1]} transform="translate(-13,-7)"/>{rim>0&&<path d={D} fill={c[1]} transform={`translate(${rim-13},${rim*.2-7})`}/>}</>}</g>
  {E('a',-62,8,16.5,21,open*bl(.04))}{E('b',14,8,20,23.5,open*bl(.12))}{Br(-66,-30-brow[1],16,brow[0],11)}{Br(16,-33-brow[3],22,brow[2],12)}<circle cx={-36} cy={39} r={5.5} fill={mix(c[1],c[2],.62)}/>
  {mouth==='smile'?<path d="M-50,65 Q-30,80 -8,65" {...RD} stroke={c[3]} strokeWidth={7}/>:mouth==='flat'?<path d="M-44,71 H-16" {...RD} stroke={c[3]} strokeWidth={7}/>:mouth==='o'?<path d="M-44,72 C-44,60 -18,60 -18,72 C-18,88 -44,88 -44,72Z" fill={c[3]}/>:mouth==='shout'?<g><path d="M-62,56 C-42,62 -10,60 6,52 C10,84 -8,102 -28,102 C-50,101 -64,82 -62,56Z" fill={c[3]}/><path d="M-56,61 C-38,66 -14,64 1,58 L-3,69 C-18,73 -38,74 -53,70Z" fill="#fffaf2"/><path d="M-44,93 C-36,82 -14,82 -9,91 C-18,102 -36,103 -44,93Z" fill="#e85c5c"/></g>:<g><path d="M-58,58 C-40,64 -14,62 2,55 C2,78 -14,88 -30,87 C-48,86 -58,76 -58,58Z" fill={c[3]}/><path d="M-52,63 C-38,67 -16,66 -3,61 L-7,71 C-20,75 -37,75 -49,71Z" fill="#fffaf2"/></g>}</g>};
