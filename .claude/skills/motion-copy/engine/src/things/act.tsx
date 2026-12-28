// Acting for faces, from curves measured on studied faces (MOVES.md, "How a face really moves").
// A face is a list of beats: at time t a new pose is wanted. Each part follows with its own delay, speed and overshoot,
// so lids lead, brows and mouth come after, head and hair last, and nothing ever stands still. Head, body and hand first go a sixth the other way.
export type Pose=Record<string,number>;
export type Beat=[number,Pose,number?];           // time, pose (only what changes), slowness (1 = as measured, 2 = half as fast)
export const step=(u:number,w:number,z:number)=>{if(u<=0)return 0;if(z>=.999)return 1-Math.exp(-w*u)*(1+w*u);const d=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*u)*(Math.cos(d*u)+z*w/d*Math.sin(d*u))};
//             delay s, speed, damping (1 = no overshoot)
export const FEEL:Record<string,[number,number,number]>={
 lid:[0,18,.66],look:[.02,34,1],brow:[.07,12,.5],mouth:[.16,11,.99],jaw:[.14,14,.5],head:[.1,7,.62],body:[.16,5.5,.75],hair:[.16,9,.38],hand:[.06,10,.58]};
const kind=(k:string)=>k.startsWith('lid')?'lid':k.startsWith('look')?'look':k.startsWith('brow')?'brow':k.startsWith('chin')||k.startsWith('jaw')?'jaw':k.startsWith('mouth')?'mouth':/^(turn|nod|tilt|sq|head)/.test(k)?'head':k.startsWith('body')?'body':k.startsWith('hair')?'hair':'hand';
export const feel=(t:number,rest:Pose,beats:Beat[])=>{const r:Pose={};for(const k of Object.keys(rest)){const [d,w,z]=FEEL[kind(k)];let v=rest[k],p=rest[k];const pre=/head|body|hand/.test(kind(k))?.17:0;for(const [at,to,slow=1] of beats)if(to[k]!==undefined){const u=(t-at-d*slow)/slow;v+=(to[k]-p)*step(u,w,z);if(pre){const a=(u+.16)/.3;if(a>0&&a<1)v-=pre*(to[k]-p)*Math.sin(a*Math.PI)**2}p=to[k]}r[k]=v}
 return r};
/** slow life: three sines without a common beat, -1..1 */
export const life=(t:number,s=0,f=1)=>.5*Math.sin(f*1.7*t+s*2.1)+.32*Math.sin(f*2.9*t+s*4.7+1)+.18*Math.sin(f*4.3*t+s*1.3+2);
/** tremble under strain: new value each 2 frames, -1..1 */
export const shake=(t:number,s=0)=>{const h=(n:number)=>{const x=Math.sin(n*127.1+s*311.7)*43758.5453;return (x-Math.floor(x))*2-1},n=t*15,i=Math.floor(n),q=n-i,e=q*q*(3-2*q);return h(i)*(1-e)+h(i+1)*e};
/** closed part of a blink, 0..1: shut in 3 frames, 1-2 frames shut, open in 5 */
export const blinks=(t:number,at:number[])=>{let m=0;for(const a of at){const f=(t-a)*30;m=Math.max(m,f<=0||f>=10?0:f<3.5?Math.pow(f/3.5,1.4):f<5?1:Math.pow(1-(f-5)/5,1.6))}return m};
