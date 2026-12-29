import os,sys; os.environ.update(LIB='./simE.so',FR='1')
exec(open('S.py').read().rsplit("\nif __name__",1)[0]); from score import prun
w=int(sys.argv[1]); u=int(sys.argv[2]); n=int(sys.argv[3]); secs=float(sys.argv[4]); clamp=int(sys.argv[5])
pos=lambda f,l:(lambda a:(a[0]+(a[2]-a[0])*l,a[1]+(a[3]-a[1])*l))(RL[min(len(RL)-1,int(round((f-q0)/dq)))])
QG=np.arange(1.8 if GRP==1 else 4.05,(3.0 if GRP==1 else 4.98),.005); LG=np.linspace(0,1,21); np_=3 if GRP==2 else 4
if clamp:
    T=np.zeros((4,len(QG),21)); nn=np.arange(0,900)
    for i in range(np_):
        bd=np.array([next((q for q in np.arange(q0,q0+dq*(len(RL)-1),dq) if math.hypot(pos(q,l)[0]-SPT[i][0],pos(q,l)[1]-SPT[i][2])<1000),9.) for l in LG])
        for b,lt in enumerate(LG):
            dl=np.abs(LG-lt)[:,None]; r=np.where(nn>0,dl/(.005*np.maximum(nn,1)),np.where(dl>1e-9,9,0)); adv=.0015*nn*(1+.25*np.sqrt(np.clip(1-r*r,0,1))); ok=r<=1.0001
            for a,q in enumerate(QG):
                g=ok&(adv>=(q-bd)[:,None]-1e-9); f=np.where(g.any(1),g.argmax(1),999); T[i,a,b]=f.min()
    T=T.copy(); C.setcl.argtypes=[dp,ct.c_int,ct.c_double,ct.c_double]; C.setcl(P(T),len(QG),float(QG[0]),.005)
    if w==0: print('first group' if GRP==1 else 'second group','bounds at side 0, q',[(round(float(QG[a]),2),T[:np_,a,0].astype(int).tolist()) for a in range(60,len(QG),20)])
for i in range(4): UB[19+i]=(len(PP[i])-6 if i<len(PP) else 0)
if os.environ.get('BACK'): pass
X=[run(((u,7,0),w*77+s,secs,None))[1:] for s in range(n)]; X.sort(key=lambda a:-a[0]); opt(u,7); r=sc(X[0][1]); g=prun([photo(X[0][1],r)],n=1)[0]
pickle.dump(X,open('CE_%d_%s_%d_%d_%d.p'%(GRP,os.environ.get('SP','1'),u,clamp,w),'wb'))
print('grp',GRP,'spot',os.environ.get('SP','1') if u else '-','clamp',clamp,[round(a) for a,_ in X],'GAME',g['score'],g['same'],g['clr'][:5],'main',r['ids'][r['mi']],r['parts'].round().astype(int).tolist(),r['k'],'q %.3f l %.2f'%(r['q'],r['l']),'view %.2f %.2f'%(X[0][1][6],X[0][1][7]))
