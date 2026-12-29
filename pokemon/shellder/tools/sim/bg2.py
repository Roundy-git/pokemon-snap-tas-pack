import os,sys; os.environ['GRP']='2'
exec(open('S.py').read().rsplit("\nif __name__",1)[0]); from score import prun; import glob
w=int(sys.argv[1]); I=[]
for f in glob.glob('G2_*.p'):
    for s,v in pickle.load(open(f,'rb')): I.append(v)
if glob.glob('R_*.p'):
    for f in glob.glob('R_*.p'):
        try:
            for c,s,v in pickle.load(open(f,'rb')):
                if len(v)==NV: I.append(np.array(v,'f8'))
        except Exception: pass
opt(0,7); S=[]
for v in I:
    v=np.clip(v,LB,_u); v[18+1:23]=0
    try: S.append((sc(v)['s'],v))
    except Exception: pass
S.sort(key=lambda a:-a[0]); U=[]
for s,v in S:
    if all(abs(v[5]-u[1][5])+50*abs(v[0]-u[1][0])>3 or abs(s-u[0])>15 for u in U): U.append((s,v))
if w==0: print('starts',len(I),[round(s) for s,_ in U[:12]])
R=[]
for j,(s,v) in enumerate(U[:12][w::4]):
    for z in range(2): _,x,b=run(((0,7,0),100*w+10*j+z,9,v)); R.append((x,b))
R.sort(key=lambda a:-a[0]); B=[(b,sc(b)) for _,b in R[:2]]; G=prun([photo(v,r) for v,r in B],n=1)
print(w,[round(a) for a,_ in R])
for (v,r),g in zip(B,G): print('  sim',round(r['s']),'game',g['score'],g['same'],g['clr'][:4],'main',r['ids'][r['mi']],r['parts'].round().tolist(),'k',r['k'],'q %.3f l %.2f'%(r['q'],r['l']),'E',r['E'].round().tolist(),'view %.2f %.2f'%(v[6],v[7]),'hits',v[12:15].round().tolist())
