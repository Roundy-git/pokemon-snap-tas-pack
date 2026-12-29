from real import *
free=int(sys.argv[1]); secs=float(sys.argv[2]); nj=int(sys.argv[3])
EY=np.load('EY.npy'); I,o=pickle.load(open('prox_%d_%d.p'%((0,0) if free else (60,121)),'rb')); E=np.load('E.npy')
J=[];us=[]
for k in np.argsort(-o[:,0]):
    S=o[k,1:].astype(int); e=E[I[k]]
    if all(np.linalg.norm(e-a)>120 or abs(S[0]-b[0])>25 for a,b in us): us.append((e,S)); J.append((EY,int(np.linalg.norm(EY-e,axis=1).argmin()),[int(x) for x in S],secs,len(J),free))
    if len(J)>=nj: break
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p: R=[r for r in p.map(opt,J,1) if r]
    R.sort(key=lambda r:-r[0]); pickle.dump(R,open('res_%s.p'%sys.argv[4],'wb'))
    for r in R: print(r[0],EY[r[1]].round(),r[2],r[3],[round(x,2) for x in r[4]],[round(float(x),3) for x in r[5]],r[6],r[7])
