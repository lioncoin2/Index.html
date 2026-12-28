// What the eight faces do in their 3 seconds. Each is a small story of two changes, played by the springs of act.tsx.
// Fields as in faces.tsx: turn, nod, tilt, sq, lag, move, body, look, shutL/R, browL/R, openL/R, off, mouth, hand, thing, near, far, x
import {feel,life,shake,blinks,Beat,Pose} from './act';
const S=Math.sin,C=Math.cos,N=(n:number)=>Array.from({length:n},(_,i)=>i),cl=(v:number,a=0,b=1)=>Math.max(a,Math.min(b,v)),ease=(t:number,a:number,d:number)=>{const u=cl((t-a)/d);return u*u*(3-2*u)};
const REST:Pose={turn:0,nod:0,tilt:0,sq:1,headx:0,heady:0,bodyx:0,bodyy:0,bodyr:0,lookx:0,looky:0,lidL:1,lidR:1,shutL:0,shutR:0,browLx:0,browLy:0,browLr:0,browRx:0,browRy:0,browRr:0,mouth:0,mouthsmile:0,mouthgasp:0,chin:0,cheek:0,mouthx:0,mouthy:0,handx:0,handy:0,handr:0,thingx:0,thingy:0,thingr:0,grip:0};
/** a big head TILTS (8-12 degrees, once in a shot, .4 s) and hardly travels: it goes this part of the way written in headx, heady. Travel alone changes the picture twice as much as in the studied faces (tools/pace.py); without the tilt it has no weight */
const HEAD=.5;
/** hold 0..1: how much the hand goes with the head (a hand that holds the cheek .9);
 rest: pose at the start; beats; blink times; drift [px/s across, px/s down, degrees/s]; tension 0..1 as function of t (tremble); breath px */
export const play=(t:number,o:{rest?:Pose,beats:Beat[],blink?:number[],drift?:number[],tense?:(t:number)=>number,breath?:number,rate?:number,seed?:number,push?:number,hold?:number})=>{
 const rest={...REST,...(o.rest||{})},soft=(a:number)=>{const r=feel(a,rest,o.beats);for(const k of ['headx','heady','sq'])r[k]=rest[k]+HEAD*(r[k]-rest[k]);for(const k of ['turn','nod'])r[k]=rest[k]+.75*(r[k]-rest[k]);return r},p=soft(t),was=soft(t-.11),h=o.hold??.12,n=o.seed||0,D=o.drift||[0,0,0],u=t-1.5,k=o.tense?o.tense(t):0,b=1.5*(o.breath??4)*S(t*(o.rate||2)+n),
  sx=3.6*k*shake(t,n),sy=2.8*k*shake(t,n+5),bl=blinks(t,o.blink||[]),bR=blinks(t-.008,o.blink||[]);
 const z=o.push??.021,q=Math.max(bl,cl(p.shutL)*.5*(rest.shutL?0:1)),late=soft(t-(h>.5?.03:.12)),bq=Math.max(blinks(t-.03,o.blink||[]),0),mq=blinks(t-.07,o.blink||[]);return {jaw:p.chin-.25*mq+.08*life(t,n+12),turn:p.turn+D[0]*u*.006+.05*life(t,n),nod:p.nod+D[1]*u*.006+.05*life(t,n+3),tilt:p.tilt+D[2]*u+.5*life(t,n+7),sq:p.sq+b*.0007-.012*bq,
  lag:cl(.55*(was.tilt-p.tilt)+.09*(was.headx-p.headx)+2.2*(was.turn-p.turn),-7,7)+.5*life(t-.15,n+7),
  move:[p.headx+D[0]*u+sx,p.heady+D[1]*u+b+sy],body:[p.bodyx+.9*late.headx+4*late.turn+D[0]*u*.3+sx*.4,p.bodyy+.5*late.heady+b*.6+sy*.3,p.bodyr+.42*late.tilt],
  look:[p.lookx+.025*life(t,n+2,2),p.looky+.02*life(t,n+4,2)],openL:p.lidL,openR:p.lidR,shutL:Math.max(cl(p.shutL),bl),shutR:Math.max(cl(p.shutR),bR),
  browL:[p.browLx+sx*.3,p.browLy+15*bq+sy*.5+2*life(t,n+8),p.browLr],browR:[p.browRx-sx*.3,p.browRy+15*bq-sy*.4+2*life(t,n+9),p.browRr],
  mouth:p.mouth*(1-.22*mq)+.04*life(t,n+13,1.4),off:{mouth:[p.mouthx+sx*.3+3*life(t,n+14),p.mouthy-7*mq],cheeks:[0,-14*p.cheek-10*Math.max(bq,q*.6)]},hand:[p.handx+h*(late.headx+D[0]*u)+sx*.5,p.handy+h*(late.heady+D[1]*u)+b*.7,p.handr+.6*life(t,n+15)],thing:[p.thingx,p.thingy,p.thingr],paw:{x:0,y:0,r:0,grip:p.grip+.06*life(t,n+11,2)},near:[-D[0]*u*.8,-D[1]*u*.5,0],far:[D[0]*u*.25,0,0],cam:1+(z>0?0:-3*z)+z*t,camFar:1-(z>0?z*.4*t:-z*.4*(3-t)),camNear:1+(z>0?z*.5*t:-z*.5*(3-t)),p,b,x:{} as any}};
/** the screw almost sits, slips, second try with more force */
export const act_effort=(t:number)=>{const A=play(t,{seed:1,rest:{lookx:.62,looky:.72,browLy:-6,thingy:4},drift:[7,9,.5],breath:3,rate:2.2,blink:[2.0],tense:t=>.35+.5*ease(t,.5,.8)*(1-ease(t,1.5,.1))+.65*ease(t,2.3,.5),beats:[
  [.25,{nod:.35,heady:12,tilt:2,lidL:.86,browLy:10,browLr:6,browRy:8,mouth:.5}],[.8,{nod:.5,heady:18,chin:-.4,cheek:.7,lidL:.74,browLy:18,browLr:9,browRy:12,mouth:1,grip:.8,thingy:-7,thingr:1.2}],
  [1.36,{nod:-.5,heady:-24,headx:-14,tilt:-6,lidL:1.24,browLy:-44,browLr:-16,browRy:-34,browRr:4,mouth:0,mouthgasp:1,chin:.9,cheek:-.3,sq:1.03,bodyy:-10,grip:-.3,thingy:16,thingr:-5,looky:.9,lookx:.74}],
  [2.06,{nod:.6,heady:20,headx:4,tilt:3,lidL:.7,browLy:20,browLr:11,browRy:12,browRr:-3,mouth:1,mouthgasp:0,chin:-.6,cheek:.8,sq:.985,bodyy:6,grip:1,thingy:0,thingr:0,looky:.72,lookx:.6}]]});
 A.x={gasp:cl(A.p.mouthgasp),tongue:cl(A.mouth*1.4),wrinkle:cl(-(A.p.browLy)/24)};return A};
/** hears it, freezes, sinks behind the blanket, looks again */
export const act_fear=(t:number)=>{const e=ease(t,.38,.16),A=play(t,{seed:2,hold:.35,rest:{lookx:-.15,looky:.25,turn:.1,headx:8},drift:[-8,4,-.4],breath:3.4,rate:3.6,push:.03,blink:[.22,1.5],tense:t=>.75*ease(t,.45,.2)+.25*ease(t,1.2,.4),beats:[
  [.38,{lidL:1.08,lidR:1.1,lookx:.82,looky:-.08,browLy:-20,browLr:-7,browRy:-22,browRr:7,mouth:1,chin:.9,cheek:-.5,sq:1.05,heady:-10}],
  [.85,{turn:-.55,nod:.35,headx:-22,heady:22,tilt:-4,sq:.975,chin:-.2,cheek:.5,bodyx:-10,bodyy:8,bodyr:-1,handy:-26,grip:1,handx:-8,mouthx:-6}],
  [1.05,{handy:-46,grip:1,heady:30,tilt:-8}],[1.7,{turn:.35,nod:-.1,headx:-4,heady:30,tilt:3,lookx:.92,looky:.04,lidL:.94,browLy:-12,browLr:-10,browRy:-24,browRr:3,handy:-40,grip:.8,chin:.4,cheek:0}],[2.25,{lookx:.7,looky:.2}],[2.45,{lookx:.93,looky:0,mouth:.8}]]});
 A.x={wide:e,snarl:cl(.5+.5*shake(t,4))*e*.5,fing:N(8).map(i=>e*(2.2*shake(t,i+20)+(i<4?0:3)*S(t*3+i))),claw:N(4).map(i=>-14*ease(t,.2+i*.09,.3)-26*ease(t,1.15+i*.06,.16)+18*ease(t,1.75+i*.07,.3)+4*S(t*7+i)),glow:.62+.16*life(t,3,3)+.1*e};return A};
/** looks at the mushroom, one brow goes up, comes nearer and does not believe it */
export const act_doubt=(t:number)=>{const A=play(t,{seed:3,rest:{lookx:.35,looky:-.15,turn:.25,tilt:3,headx:10},drift:[-6,3,-.5],breath:3.2,rate:1.8,blink:[.98,2.42],beats:[
  [.32,{lookx:-.85,looky:.3,turn:-.35,headx:-10,tilt:0,browLy:-4}],[1.06,{browRy:-30,browRr:-6,browLy:12,browLr:7,lidR:.86,lidL:1.06,mouth:1,chin:-.7,cheek:.7,turn:-.1,nod:-.35,tilt:9,headx:20,heady:-12,mouthx:10,handr:9,thingr:13,handx:6}],
  [1.5,{handr:-3,thingr:-6,handx:-4}],[1.85,{turn:-.7,nod:.35,tilt:0,headx:-14,heady:14,lidR:.68,lidL:.92,browRy:-26,browLy:16,browLr:10,chin:.3,cheek:.4,lookx:-.78,looky:.36,handr:-5,grip:.6,thingr:-10,handy:-12,mouthx:-6}]]}),
 r=play(t-.22,{seed:3,rest:{tilt:3,headx:10},beats:[[.32,{tilt:0,headx:-10}],[1.06,{tilt:9,headx:20}],[1.85,{tilt:0,headx:-14}]]});
 A.x={ring:cl((r.p.headx-A.p.headx)*.7-A.p.tilt*.6,-16,16)+3*S(t*5),squint:cl((-A.p.browRy)/30),lid:cl(A.p.browLy/16)};return A};
/** the petal falls, the eyes go down with it, a long breath out */
export const act_sorrow=(t:number)=>{const q=ease(t,1.05,.95),A=play(t,{seed:4,hold:.85,rest:{lookx:.72,looky:.42,browLy:2,browRy:2},drift:[-4,7,-.35],breath:4,rate:1.5,push:.014,blink:[.62,2.2],beats:[
  [.1,{heady:-14,nod:-.15,bodyy:-10,sq:1.012,browLy:-9,browLr:-4,browRy:-9,browRr:4},2.4],[1.1,{looky:.7,lidL:1.08,lidR:1.08}],[1.28,{looky:.95,lookx:.8}],[1.46,{looky:1.2}],[1.66,{looky:1.45,lookx:.74}],[1.72,{browLy:-24,browLr:-12,browRy:-22,browRr:12}],[1.86,{mouth:1,chin:.4}],
  [1.9,{heady:26,nod:.4,tilt:-9,turn:-.2,headx:-16,bodyy:14,sq:.975,handy:14,grip:.8,lidL:.68,lidR:.7,cheek:1,thingr:5},1.3],[2.62,{looky:1,lookx:-.1,chin:-.2,browLy:-10,browRy:-8}]]});
 A.thing[2]+=3*S(t*1.6)+5*Math.exp(-3*Math.max(0,t-1.05))*S((t-1.05)*11)*(t>1.05?1:0);A.x={petal:q};return A};
/** it opens: thrown back by it, then drawn to it */
export const act_wonder=(t:number)=>{const g=ease(t,.3,.85),A=play(t,{seed:5,hold:.25,rest:{lookx:.5,looky:.85,nod:.25,heady:10,browLy:24,browRy:28,lidL:.84,lidR:.84},drift:[8,-5,.5],breath:3.4,rate:2.4,blink:[1.42],beats:[
  [.42,{lidL:1.1,lidR:1.1,browLy:-2,browLr:-4,browRy:-4,browRr:4,mouth:1,nod:-.22,turn:-.25,headx:-24,heady:0,sq:1.05,chin:1,cheek:-.6,bodyy:-10,tilt:-3,looky:.7,handy:6}],
  [1.5,{nod:.4,turn:.3,headx:-56,heady:8,sq:.995,tilt:9,lookx:.62,looky:.8,browLy:2,browRy:-4,mouth:.6,chin:-.1,cheek:1,mouthsmile:1,handy:20,handx:14,mouthx:6,grip:.8}],[2.25,{lookx:.5,looky:.5,lidL:1.04,lidR:1.06,mouth:.5}]]});
 A.thing[2]+=3*S(t*2.2)+7*Math.exp(-3.2*Math.max(0,t-.9))*S((t-.9)*10)*(t>.9?1:0);A.x={smile:cl(A.p.mouthsmile),grow:g+.08*Math.exp(-4*Math.max(0,t-1.1))*S((t-1.1)*13)*(t>1.1?1:0),pulse:.05*S(t*4.2)+.06*(A.p.lidL-1),rays:N(3).map(i=>3*S(t*.6+i)),shine:N(3).map(i=>.5+.5*S(t*1.7+i*2))};return A};
const fly=(t:number)=>[190+70*S(t*2.3)+34*S(t*5.1+1),216+62*S(t*3.4+1)+22*S(t*7.7)];
/** follows it with eyes, then head; has enough: the fist */
export const act_anger=(t:number)=>{const [ax,ay]=fly(t),[ex,ey]=fly(t-.06),[hx,hy]=fly(t-.2),A=play(t,{seed:6,rest:{handy:380,handr:20,heady:-22,browLy:-16,browLr:-7,browRy:-24,browRr:6,lidL:1.08,lidR:1.1,chin:.2},drift:[-6,-4,-.3],breath:4,rate:3.2,push:.012,blink:[1.28],tense:t=>.2+.35*ease(t,.4,.7)+.6*ease(t,1.35,.3),beats:[
  [.45,{browLy:4,browLr:0,browRy:-16,mouth:.3}],[.95,{browLy:14,browLr:2,browRy:8,browRr:-3,mouth:.55,cheek:.4,lidL:.92,lidR:.95}],[.9,{bodyy:-26,bodyr:-2.4}],[.8,{handy:-70,handr:-6,grip:.6},1.9],
  [1.36,{lidL:.72,lidR:.8,browLy:24,browLr:6,browRy:11,browRr:-4,mouth:1,nod:.45,turn:-.25,heady:-12,headx:-14,tilt:-4,sq:.965,chin:-.8,cheek:1,bodyx:-8}],[1.7,{handy:-130,handr:12,handx:20,bodyy:-30}],[2.0,{handy:150,handx:10,handr:-8,grip:1,bodyy:10,heady:14,headx:-22,tilt:-9,turn:-.45},.6],[2.3,{lidL:1.1,lidR:1.12,browLy:-8,browLr:-6,browRy:-22,browRr:5,mouth:.35,cheek:0,chin:.5}]]});
 A.turn+=(hx-190)*.0042;A.nod+=(hy-216)*.0036;A.tilt+=(hx-190)*.016;A.look=[-.62+(ex-190)*.0036,-.42+(ey-216)*.0032];
 A.thing=[ax,ay,-8+10*S(t*5)+(ax-hx)*.12];A.x={wing:t*40,nostril:cl(.5+.5*S(t*5.4))*(.4+.6*cl(A.mouth))};return A};
/** breathes it in, holds, sinks with a smile; one eye looks whether there is more */
export const act_bliss=(t:number)=>{const A=play(t,{seed:7,rest:{shutL:1,shutR:1,heady:8,nod:.15},drift:[4,-3,.4],breath:2.4,rate:1.6,push:-.018,beats:[
  [.05,{heady:-26,nod:-.5,tilt:-4,sq:1.022,browLy:-16,browRy:-20,browLr:-4,browRr:4,bodyy:-16,handy:-16,handx:8,chin:.3},2],
  [1.2,{heady:16,nod:.3,tilt:6,turn:-.2,headx:-12,sq:.985,browLy:2,browRy:4,browLr:0,browRr:0,bodyy:10,mouth:1,cheek:.6,grip:.8},1.3],
  [.95,{handy:-52,handx:40,handr:6},1.4],[1.4,{mouthsmile:1,cheek:1,chin:-.4}],[1.6,{browLy:-20,browRy:-24,browRr:-3,shutL:0,shutR:0}],[1.75,{tilt:-7,turn:-.4,headx:4}],[2.4,{browLy:-6,browRy:-8,lidL:.86,lidR:.86,cheek:1.3,mouthsmile:.7}],[2.4,{handy:-14,handx:10,handr:0},1.6]]});
 A.x={smile:cl(A.p.mouthsmile),peek:cl((1-A.p.shutR)*1.3),steam:t};return A};
/** looks, is pinched, thrown back; a second throb; dares one look */
export const act_pain=(t:number)=>{const hit=ease(t,.34,.07),w=t-.4,k=w<0?0:Math.exp(-1.5*w),w2=t-1.45,k2=w2<0?0:Math.exp(-2.6*w2),A=play(t,{seed:8,rest:{shutL:.12,looky:.7,lookx:-1,tilt:-3,headx:-14},drift:[5,-3,.3],breath:3.4,rate:4,tense:()=>1.0*(k+.7*k2)+.15*hit,beats:[
  [.35,{shutL:0,lidL:1.14,browLy:-26,browLr:-8,handy:-66,handr:10,handx:26,bodyy:-20,sq:1.045,chin:.4}],[.38,{mouth:.45,headx:26,tilt:6}],[.6,{shutL:1.02,browLy:14,browLr:5,mouth:1,chin:-.3,cheek:1,tilt:13,headx:32,heady:-20,nod:-.4,sq:.96,bodyx:12,bodyr:1.5}],[.95,{handy:-6,handr:2,handx:4,bodyy:0}],
  [.95,{tilt:6,headx:10,heady:8,nod:.15,sq:.99,mouth:.7,browLy:8,chin:-.2}],[1.45,{tilt:11,headx:22,heady:-10,nod:-.2,chin:.8,sq:1.02,mouth:1.15,browLy:26,browLr:9,handy:-34,handr:5}],
  [1.8,{handy:0,handr:0}],[1.95,{shutL:.3,browLy:12,browLr:9,mouth:.7,tilt:-6,nod:.4,headx:-12,heady:10,lookx:-1,looky:.6,chin:-.3}]]});
 const r=A.hand[2]*Math.PI/180;/* the claw hangs on the finger tip, also when the hand turns about its wrist */A.thing=[A.hand[0]+236*(1-C(r))+351*S(r),A.hand[1]-236*S(r)+351*(1-C(r)),(18*k+13*k2+3)*S(t*17)*hit];A.x={hit,hurt:cl(k+k2+.3)*hit,squeeze:cl(k2+shake(t,3)*.4)*hit,pulse:.5+.5*S(t*7.4),drop:[0,1].map(i=>{const s=.46+i*.12,u=Math.max(0,t-s);return [ease(t,s,.12)*(1-ease(t,s+.95,.25)),1.9*u,-1.5*u+4.2*u*u]}),legs:t*14,claw:14*S(t*9)};return A};
