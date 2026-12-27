"""Eyes and exam for things the skill never drew (agents/takhayyuli.md). Nothing it downloads goes into the skill.
imagine.py refs OUT_DIR "english words" [N] [commons,wellcome,nasa,inat]
                                              N free pictures, one sheet, credits.json (page, author, licence). wellcome = body, nasa = machines and space, inat = animals and plants (latin name). One call at a time
imagine.py exam OUT_DIR KIND[:json fields] .. every thing alone, no word: big, far away (70 px), as a flat shadow, three moments; numbered, names only in key.json
imagine.py cards                              what was imagined so far, how, and what the stranger said"""
import sys,os,json,re,time,subprocess,urllib.request,urllib.parse
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PY=sys.executable; UA={'User-Agent':'motion-copy-reference/1.0'}
def get(u,n=5):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
        except Exception as e:
            if i==n-1: print('  not loaded:',str(e)[:60],u[:70]); return b''
            time.sleep(max(3,int((getattr(e,'headers',None) or {}).get('Retry-After') or 0))+2*i)
api=lambda u,**k:json.loads(get(u+'?'+urllib.parse.urlencode(k)) or b'{}'); cut=lambda v:re.sub('<[^>]+>','',str(v or '')).strip()[:90]
def commons(q,n):
    P=api('https://commons.wikimedia.org/w/api.php',action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=n*2,prop='imageinfo',iiprop='url|extmetadata',format='json').get('query',{}).get('pages',{}).values()
    for p in sorted(P,key=lambda p:p['index']):
        m=p['imageinfo'][0]; e=m.get('extmetadata',{}); v=lambda k:cut(e.get(k,{}).get('value'))
        yield 'https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(p['title'][5:])+'?width=640',m['descriptionurl'],v('Artist'),v('LicenseShortName'),v('ImageDescription') or p['title']
def nasa(q,n):
    for p in api('https://images-api.nasa.gov/search',q=q,media_type='image',page_size=n*2).get('collection',{}).get('items',[]):
        d=p['data'][0]; l=p.get('links') or []
        if l: yield l[0]['href'],'https://images.nasa.gov/details/'+d['nasa_id'],d.get('center','NASA'),'NASA media guidelines',cut(d.get('title'))
def wellcome(q,n):
    for p in api('https://api.wellcomecollection.org/catalogue/v2/images',query=q,pageSize=n*2).get('results',[]):
        l=p['locations'][0]; yield l['url'].replace('/info.json','/full/640,/0/default.jpg'),'https://wellcomecollection.org/images?query='+p['id'],cut(l.get('credit')),l['license']['label'],cut(p.get('source',{}).get('title'))
def inat(q,n):
    for p in api('https://api.inaturalist.org/v1/observations',taxon_name=q,photos='true',photo_license='cc0,cc-by',quality_grade='research',order_by='votes',per_page=n*2).get('results',[]):
        h=p['photos'][0]; yield h['url'].replace('square','medium'),p['uri'],cut(h.get('attribution')),h.get('license_code'),cut(p.get('species_guess'))
SRC=dict(commons=commons,nasa=nasa,wellcome=wellcome,inat=inat)
def refs(out,q,n=6,src='commons,wellcome,nasa'):
    from PIL import Image,ImageDraw
    import io
    os.makedirs(out,exist_ok=True); C=[]; I=[]; src=src.split(',')
    for k in src:
        for u,page,who,lic,says in SRC[k](q,n):
            if len(I)>=n: break
            if 'copyright' in str(lic).lower() or not lic: continue
            try: im=Image.open(io.BytesIO(get(u,3))).convert('RGBA'); w=Image.new('RGBA',im.size,'white'); w.alpha_composite(im); im=w.convert('RGB')
            except Exception: continue
            im.thumbnail((480,360)); I.append(im); C.append(dict(n=len(I),source=k,page=page,author=who,licence=lic,says=says)); time.sleep(.8)
    if not I: sys.exit('no picture: other words, another source ('+' '.join(SRC)+'), or ask the user for one')
    s=Image.new('RGB',(3*490,-(-len(I)//3)*370),'#444'); d=ImageDraw.Draw(s)
    for i,im in enumerate(I): x,y=i%3*490,i//3*370; s.paste(im,(x+5,y+5)); d.text((x+12,y+10),str(i+1),fill='red')
    s.save(out+'/sheet.jpg'); json.dump(C,open(out+'/credits.json','w'),ensure_ascii=False,indent=1); print(out+'/sheet.jpg')
    for c in C: print(c['n'],c['source'],c['licence'],'|',c['says'])
def exam(out,K):
    from PIL import Image,ImageDraw
    F=out+'/film'; os.makedirs(F,exist_ok=True); sc=[]; key={}
    for i,k in enumerate(K):
        k,_,j=k.partition(':'); f=json.loads(j) if j else {}; key[i+1]=k; whole=f.pop('whole',0); base=dict(type='object',kind=k,id='z',**f)
        L=[dict(base,x=640,y=360,w=1280,idle=0,quiet=True)] if whole else [dict(base,x=640,y=360,w=f.get('w',520))]
        sc+=[dict(id=f'b{i}',lines=[],sec=6,why='exam',world=f.get('world','thought-violet'),layers=L)]
        sc+=[dict(id=f's{i}',lines=[],sec=1,why='exam',world='white-ice',layers=[dict(base,x=640,y=360,w=1280 if whole else 90)])]
    json.dump(dict(title='exam',exam=1,start=0,lines=[],pictures={},rigs={},scenes=sc),open(F+'/film.json','w'),ensure_ascii=False)
    T=[]; 
    for i in range(len(K)): T+=[7*i+1,7*i+3,7*i+5,7*i+6.5]
    tmp=out+'/all.jpg'; r=subprocess.run([PY,S+'/tools/film.py','still',F,tmp]+[str(x) for x in T],capture_output=True,text=True)
    if not os.path.exists(tmp): sys.exit('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if 'ERROR' in l or 'Error:' in l)[:900])
    json.dump(key,open(out+'/key.json','w'))
    print(tmp,'(4 pictures for each thing: 1 s, 3 s, 5 s, far away)')
def cards():
    for c in json.load(open(S+'/library/imagined.json')): print(f"{c['kind']:12} {c['way']:8} tries {c['tries']}  stranger: {c['stranger']}  weak: {c['weak']}")
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['refs']: refs(a[1],a[2],int(a[3]) if len(a)>3 else 6,*a[4:5])
    elif a[:1]==['exam']: exam(a[1],a[2:])
    elif a[:1]==['cards']: cards()
    else: print(__doc__)
