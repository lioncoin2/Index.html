"""Trial of the third look: takes the drawings n_coin, n_year (night2.tsx) and n_week (night6.tsx), keeps every piece and gives them bright colours. Written files: mix2.tsx, mix6.tsx (kinds m_..). Run: gen.py OUTDIR"""
import re,sys,os
D=sys.argv[1].rstrip('/')+'/'; O=os.path.dirname(os.path.abspath(__file__))+'/../../engine/src/things/'
def rep(s,a,b,n=1):
    assert s.count(a)>=1,a[:80]; return s.replace(a,b) if n==0 else s.replace(a,b,n)
s=open(O+'night2.tsx').read()
s=rep(s,"HALL=['#041426','#07203a','#0a2d48','#0c384f','#10465e']","HALL=['#2418a0','#1c44c4','#1c74d4','#1c9cd8','#34ccd4'],COAT3=['#ff5c8c','#ffac3c','#8c58f8','#2cd0b0','#ff7c4c','#4c8cff','#f4f0ff'],HAIR3=['#3c1c8c','#a02c84','#f08c3c','#5c2ca8','#ffd45c','#2c1c6c'],SKIN3=['#ffb48c','#e88c64','#b8644c','#ffc8a0','#8c4848']")
s=rep(s,"c=[HALL[3],'#0b3049','#08263f','#061e37','#051a32','#051a32'][k],top=[HALL[4],HALL[3],'#0b3049','#08263f','#07213a','#061e37'][k],low=[HALL[2],HALL[1],'#061c34','#05182e','#041529','#041529'][k]","c=[HALL[3],'#2080dc','#2c60dc','#4048d4','#5438c8','#6030c0'][k],top=[HALL[4],'#40bce8','#4894f0','#5c74ec','#7058e0','#8048d8'][k],low=[HALL[2],HALL[1],'#2448c4','#3434b8','#4028ac','#4c24a4'][k]")
i=s.index("c=k===0?[HALL[1],'#124a5c'"); j=s.index(";return",i); s=s[:i]+"far=['#1c74d4','#2c70dc','#3c60dc','#4c4cd4','#5c3ccc','#6434c4'][k],pk=(A:string[],n:string)=>mix(A[Math.floor(R(n+q.id)*A.length)%A.length],far,[.04,.14,.28,.42,.55,.6][k]),c=[pk(HAIR3,'hc'),pk(COAT3,'cc'),pk(SKIN3,'sc')]"+s[j:]
s=rep(s,'fill="#1c1c5c"/>})}</g>})()}','fill="#ffd06c"/>})}</g>})()}')
s=rep(s,"mix(HALL[2],'#0e3d50',lamp)","mix(HALL[2],'#6c34d8',lamp)"); s=rep(s,"mix(HALL[2],'#22888c',lamp)","mix(HALL[2],'#a060fc',lamp)"); s=rep(s,"mix(HALL[2],'#1a7480',lamp)","mix(HALL[2],'#8448e8',lamp)"); s=rep(s,"<path d={shut(shadow)} fill={HALL[1]}/>",'<path d={shut(shadow)} fill="#4c24b4"/>')
s=rep(s,"'#0a2440'","'#2c34b0'",0); a=s.index("the row we sit in"); b=s.index("under the coin in the dark"); q=s[a:b]; q=q.replace('#030e1e','#3c1894').replace('#141450','#ff8c4c').replace('fill={HALL[1]}','fill="#f0509c"').replace('fill={HALL[2]}','fill="#1cb8a8"').replace('fill={HALL[4]}','fill="#fff0c4"'); s=s[:a]+q+s[b:]
# the coin
s=rep(s,'<rect x={-20} y={-20} width={1320} height={760} fill="#090420"/>','''<Run id={id+'bg'} a={[0,-40]} b={[0,640]} c={[['#2410a0',0],['#5c18b8',.32],['#c0209c',.62],['#ff4c84',.86],['#ff8c5c',1]]}/><rect x={-20} y={-20} width={1320} height={760} fill={sl(id+'bg')}/>
   {N(26).map(i=>{const X=R('q1'+i)*1300,Y=R('q2'+i)*330;return <path key={i} opacity={.85} transform={`translate(${f1(X)},${f1(Y)}) scale(${f1((i%5?4:12)+2*S(t*4+i))})`} d={STAR} fill={i%2?'#ffd4f0':'#c4b8ff'}/>})}
   {([[150,330,.95,'#4c6cfc','#3440d0','#74b4ff'],[1130,262,1.1,'#e03cb4','#9c24bc','#ff84c4'],[470,372,.6,'#a02cc8','#7020b4','#e060c8'],[930,384,.66,'#ff7484','#d83c94','#ffb48c']] as any[]).map(([X,Y,k,c,d,e],n)=><g key={'cl'+n} transform={`translate(${f1(X+(n%2?-1:1)*9*t)},${Y}) scale(${k})`}><Run id={id+'cq'+n} a={[0,-170]} b={[0,86]} c={[[e,0],[c,.5],[d,1]]}/>{[[-190,10,70],[-100,-40,96],[20,-60,120],[136,-20,88],[214,24,56]].map(([a0,b0,q],j)=><circle key={j} cx={a0} cy={b0+4*S(t*1.6+j+n)} r={q} fill={sl(id+'cq'+n)}/>)}<path d={box(-196,0,414,80,30)} fill={sl(id+'cq'+n)}/>{[[-60,34,70],[70,30,84],[170,46,46]].map(([a0,b0,q],j)=><circle key={'b'+j} cx={a0} cy={b0+3*S(t*1.3+j*2)} r={q} fill={d} opacity={.75}/>)}</g>)}''')
s=rep(s,"{[[860,'#0d0629'],[690,'#110833'],[530,'#170a40'],[385,'#1f0c4e']].map(([k,c]:any)=><path key={k} d={ring(k)} fill={c}/>)}","{[530,385].map((k:any)=><path key={k} d={ring(k)} fill=\"#ffb45c\" opacity={.1}/>)}")
s=rep(s,"mix('#b41c7c','#4c2ce0',sw)","mix('#ff8c3c','#ff5cc4',sw)")
s=rep(s,"['#220e54','#1a0b45','#120736'][k]","['#9c24b0','#6c1cb4','#4418a4'][k]")
i=s.index("<path d={Q.map((e:any)=>{const u=x-e.X"); j=s.index("<path d={soft2([...Q.map((e:any)=>[e.X,e.Y+e.q*1.35])",i)
s=s[:i]+"{Q.map((e:any,i:number)=>{const u=x-e.X,w=y-e.Y,m=Math.hypot(u,w)||1,z=e.q*.15,f=[.62,.4,.2][k];return <g key={'v'+i}><path d={ell(e.X,e.Y+e.q*1.95,e.q*1.55,e.q*1.05)} fill={mix(COAT3[Math.floor(R('w'+k+i)*6)],c,f)}/><path d={hd({...e,X:e.X-u/m*z,Y:e.Y-w/m*z})} fill={mix(['#3c1c9c','#b42c8c','#5c2cb8','#2c1c84','#e0487c','#1c74bc'][Math.floor(R('y'+k+i)*6)],c,f)}/></g>})}"+s[j:]
s=rep(s,"[-120,900]])+'Z'} fill={c}/></g>","[-120,900]])+'Z'} fill={c} opacity={k===2?.0:.0}/></g>")
s=rep(s,"L={LT[T]} team","L={Math.max(.86,LT[T])} team"); s=rep(s,"d='#1a0a40'","d='#6c2cb8'")
open(D+'mix2.tsx','w').write(s.replace('night2','mix2').replace(' n_year:',' m_year:').replace(' n_coin:',' m_coin:').replace("{n_year:","{m_year:").replace(",n_coin:",",m_coin:"))
s=open(O+'night6.tsx').read()
i=s.index("PDUSK={"); j=s.index('}',i)+1
s=s[:i]+"PDUSK={red:['#f0503c','#dc3848','#bc2858','#981c64'],dial:['#ffe8c4','#ffd09c','#f0ac84'],bell:['#24c49c','#189c8c','#107c80','#0c6474'],iron:['#7048e0','#5c38c4','#4428a4'],glove:['#3cd0ac','#28ac98','#1c8884'],boot:['#8450ec','#6438c8','#4c2ca8'],brass:['#ffc040','#f8942c','#dc702c'],num:'#3c1464',hot:'#e82c4c',ink:'#2c1064',lid:['#dc3848','#bc2858'],white:'#fff4e0',mouth:'#50104c',tongue:'#ff6c84',hole:'#40105c'}"+s[j:]
i=s.index("const WD={"); j=s.index('},',i)+2
s=s[:i]+"const WD={wall:['#ff8c4c','#ffb84c','#ff9c48','#ffe07c'],desk:['#3c50e4','#3444d0','#4860f0'],seam:'#2830b0',edge:['#f0488c','#6480ff'],pad:'#14a48c',lit:['#64a0ff','#5890f8','#74b0ff'],litS:'#3c68e0',litPad:'#3ce0a4',padE:'#14907c',shade:'#3430b8',shPad:'#148888',beam:'#fff08c'},"+s[j:]
for a,b in(("['#4c1c14','#3c1418','#54240f']","['#f0407c','#8c4cf4','#1cbcac']"),('fill="#280a0a"/>','fill="#fff0d0"/>'),('fill="#200808"/>','fill="#5c2cc0"/>'),('stroke="#6c3018" strokeWidth={4}','stroke="#ffd85c" strokeWidth={5}'),('fill="#0e0304"','fill="#6c20a0"')): s=rep(s,a,b)
i=s.index('chD={'); j=s.index('}',i)+1; s=s[:i]+"chD={c:['#24b8b0','#fff0d8','#e8d0f0','#189ca0'],w:['#ffa040','#f07c34','#cc5430']}"+s[j:]
open(D+'mix6.tsx','w').write(s.replace('night6','mix6').replace(' n_rust:',' m_rust:').replace(' n_week:',' m_week:').replace("{n_rust:","{m_rust:").replace(",n_week:",",m_week:"))
