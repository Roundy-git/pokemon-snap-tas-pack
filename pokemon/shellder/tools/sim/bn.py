import os,sys
os.environ['LIB']='./simB.so'
exec(open('S.py').read().rsplit("\nif __name__",1)[0]); import multiprocessing as mp; from score import prun
LB[20]=205; UB[20]=206; C.setfb(int(os.environ.get('FB','1'))); secs=float(sys.argv[1]); n=int(sys.argv[2]); hm=int(sys.argv[3])
with mp.Pool(1) as p: X=p.map(run,[((1,hm,0),s*13+5+1000*int(os.environ['W']),secs,None) for s in range(n)],1)
X.sort(key=lambda x:-x[1]); opt(1,hm); B=[(x[2],sc(x[2])) for x in X[:3]]; G=prun([photo(v,r) for v,r in B],n=1)
print('SP',os.environ.get('SP'),'FR',FR,'FB',os.environ.get('FB'),'all',[round(x[1]) for x in X])
for (v,r),g in zip(B,G): print('  sim',round(r['s']),'game',g['score'],g['same'],g['clr'][:5],'main',r['ids'][r['mi']] if r['mi']>=0 else None,r['ids'],r['parts'].round().astype(int).tolist(),'k',r['k'],'q %.3f l %.2f'%(r['q'],r['l']),'E',r['E'].round().tolist(),'yaw %.2f pit %.2f t603 %.0f'%(v[6],v[7],v[10]))
pickle.dump([(x[1],x[2]) for x in X],open('N2'+os.environ['W']+'_%s_%s_%s.p'%(os.environ.get('SP'),FR,os.environ.get('FB')),'wb'))
