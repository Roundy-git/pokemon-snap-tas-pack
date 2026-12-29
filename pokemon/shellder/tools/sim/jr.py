# from the ceiling shots to rides the cart can really do: match jump timings and place with a full steering search, then score
import os,sys; os.environ.update(LIB='./sim.so',FR='0',SP='1')
exec(open('S.py').read().rsplit("\nif __name__",1)[0]); from score import prun
rng=np.random.default_rng(5); T=[]
for f in ('CE_1_1_0_1_0.p','CE_1_1_0_1_1.p'):
    for s,v in pickle.load(open(f,'rb'))[:4]: T.append(v)
opt(0,7); X=[]
for j,v in enumerate(T[:4]):
    v=np.array(v); v[19:23]=0; v=np.clip(v,LB,_u); X.append(run(((0,7,0),j+1,14,v))[1:])
X.sort(key=lambda a:-a[0]); r=sc(X[0][1]); g=prun([photo(X[0][1],r)],n=1)[0]; print('real rides near the ceiling shot',[round(a) for a,_ in X],'GAME',g['score'],r['k'],'q %.3f l %.2f'%(r['q'],r['l']),'view %.2f'%X[0][1][6])
