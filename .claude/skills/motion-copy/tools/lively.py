"""Is our film as alive as the studied ones? The same measurement on both sides (movers.py), second by second.
lively.py learn                      library/motion/*.json + the notes of library/shots -> library/lively.json
lively.py check FILM_FOLDER VIDEO [--jobs=3]   each scene against all studied seconds, then the whole film; exit 1 when the film lies under every one of the studied films in two rows or more
Rows, per second: own = things that go their own way at once (pieces lying in each other count once) / field = speed of what is no piece (smoke, liquid, crowds, far layers), px a second x its share of the picture / events = things a second that pop up, vanish, light up or change colour / still = share of the seconds in which nothing goes its own way and nothing happens"""
if __name__=='__main__' and len(__import__('sys').argv)<2: raise SystemExit(print(__doc__))
import sys,os,json,numpy as np
import movers as M
O=M.L+'/lively.json'
def seconds(s):
    b=next((p for p in s['parts'] if p.get('back')),None); W=[]; R=[]
    for p in s['parts']:
        if p is b: continue
        X=M.rows(p,b); v=np.hypot(*np.gradient(X[:,:2],axis=0).T)*30+np.abs(np.gradient(X[:,3]))*30*np.hypot(*p['box'][2:])/115+np.abs(np.gradient(X[:,2]))*30*np.hypot(*p['box'][2:])/2; W.append((p,X,np.convolve(np.pad(v,3,'edge'),np.ones(7)/7,'valid')))
    F=np.array(s['field']) if s['field'] else np.zeros((1,7))
    for x in np.arange(0,max(1,round(s['d'])),1.):
        x=min(x,max(0,s['d']-1)); B=[]
        for p,X,v in W:
            i,j=int((x-p['t0'])*30),int((x+1-p['t0'])*30)
            if j<=5 or i>=len(v)-5: continue
            q=v[max(0,i):j]
            if q.mean()<9: continue
            k=min(len(v)-1,max(0,(i+j)//2)); w,h=p['box'][2]*X[k,2]/2+8,p['box'][3]*X[k,2]/2+8; B.append((X[k,0]-w,X[k,1]-h,X[k,0]+w,X[k,1]+h))
        B.sort(key=lambda r:-(r[2]-r[0])*(r[3]-r[1])); keep=[]
        for r in B:
            a=(r[2]-r[0])*(r[3]-r[1])
            if all(max(0,min(r[2],k[2])-max(r[0],k[0]))*max(0,min(r[3],k[3])-max(r[1],k[1]))<.6*a or (k[2]-k[0])*(k[3]-k[1])>12*a for k in keep): keep.append(r)
        f=F[(F[:,0]>=x-.01)&(F[:,0]<x+1)]; f=f if len(f) else F[-1:]; e=sum(x<=q[0]<x+1 and q[4]*q[5]>=3000 for q in s['events']); R.append((len(keep),float((f[:,1]*f[:,2]).mean()),e,float(not keep and not e and (f[:,1]*f[:,2]).mean()<3)))
    return R
def q(R): A=np.array(R); return dict(own=np.percentile(A[:,0],(25,50,75)).round(1).tolist(),field=np.percentile(A[:,1],(25,50,75)).round(1).tolist(),events=[round(float(A[:,2].mean()),2)],still=[round(float(A[:,3].mean()),3)],seconds=len(A))
def learn():
    A=[]; T={}; F={}
    for f in sorted(os.listdir(M.L+'/motion')):
        n=f[:-5]; N={s['t']:s for s in json.load(open(f'{M.L}/shots/{n}.json'))['shots']}; F[n]=[]
        for s in M.lib(n):
            r=seconds(s); F[n]+=r; A+=r
            for t in N[s['t']]['tags']: T.setdefault(t,[]).append((n,r))
    J=dict(all=q(A),films={n:q(r) for n,r in F.items()},tags={t:dict(q([x for _,r in v for x in r]),shots=len(v),films=len({n for n,_ in v})) for t,v in sorted(T.items(),key=lambda x:-len(x[1])) if len(v)>=6})
    json.dump(J,open(O,'w'),indent=0,separators=(',',':')); print(json.dumps(J['all'])); [print(n,json.dumps(r)) for n,r in J['films'].items()]
def check(D,V,o):
    from multiprocessing import Pool
    J=json.load(open(O))
    import subprocess as sp; d=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V])); C=cuts(D,d); L=[dict(t=a,d=b-a,id=i) for i,a,b in C if b-a>.6]
    with Pool(int(o.get('jobs',3))) as p: R=p.map(M.job,[(V,s,0) for s in L],chunksize=1)
    al=[]; a=J['all']; print(f"{'scene':16s} sec  own  field events still   (studied middle: own {a['own'][1]} field {a['field'][1]} events {a['events'][0]} still {a['still'][0]})")
    for s,r in zip(L,R): x=seconds(r); al+=x; m=q(x); print(f"{s['id'][:16]:16s} {s['d']:4.1f} {m['own'][1]:4.1f} {m['field'][1]:6.1f} {m['events'][0]:6.2f} {m['still'][0]:5.2f}",'<- under the lowest quarter: '+', '.join(k for k in('own','field') if m[k][1]<a[k][0]) if any(m[k][1]<a[k][0] for k in('own','field')) else '')
    m=q(al); lo=[k for k in('own','field') if m[k][1]<min(x[k][1] for x in J['films'].values())]+(['events'] if m['events'][0]<min(x['events'][0] for x in J['films'].values()) else [])+(['still'] if m['still'][0]>max(x['still'][0] for x in J['films'].values())+.03 else [])
    print('FILM',json.dumps(m),'under the studied films in:',lo or 'nothing'); sys.exit(len(lo)>=2)
def cuts(D,d):
    """scene times as film.py sees them"""
    import subprocess as sp
    t=sp.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'film.py'),'times',D],capture_output=True,text=True).stdout
    try: return [(s['id'],s['from'],min(d,s['to'])) for s in json.loads(t)]
    except ValueError: return [(f'{x:.0f}s',x,min(d,x+6)) for x in np.arange(0,d-.7,6)]
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[:2]!='--']; o=dict((x[2:]+'=1').split('=')[:2] for x in sys.argv[1:] if x[:2]=='--')
    learn() if a[0]=='learn' else check(a[1],a[2],o)
