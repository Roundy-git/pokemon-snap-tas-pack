from S2 import *
C.fix.restype=ct.c_double; C.fix.argtypes=[ct.c_uint64,ct.c_int,dp,dp,ct.POINTER(ct.c_int),ct.c_int,ct.c_int,dp]
C.sett(T.ctypes.data_as(fp),0,TC.ctypes.data_as(bp))
def fr(r):
    E=np.array(r['eye'],'f8').copy(); D=np.array([r['m'][k][:4] for k in(1,2,3)],'f8').copy(); st=(ct.c_int*3)(*[round((r['m'][k][4]%60)*2) for k in(1,2,3)]); return E,D,st
def job(a):
    r,mask,gap,seed,it=a; E,D,st=fr(r); b=np.zeros(6); s=C.fix(seed,it,P(E),P(D),st,mask,gap,P(b)); return s,r['i'],mask,b
if __name__=='__main__':
    import multiprocessing as mp
    lo,hi,stp,it=map(int,sys.argv[2:6]); MG=[(int(x),0) for x in sys.argv[6].split(',')]; NS=int(sys.argv[7])
    for n in sys.argv[1].split(','):
        R=pickle.load(open('trk_%s.p'%n,'rb')); J=[(r,m,gp,s,it) for r in R[lo:hi:stp] for m,gp in MG for s in range(NS)]
        with mp.Pool(4) as p: X=p.map(job,J,4)
        T={}
        for s,i,m,b in X:
            if s>T.get((i,m),(0,))[0]: T[i,m]=(s,b)
        print(n); 
        for i in sorted({k[0] for k in T}): print(i,round(R[i]['q'],3),[(m,round(T[i,m][0])) for m in sorted({m for m,_ in MG})],T[i,MG[-1][0]][1].round(2).tolist())
        pickle.dump(T,open('F_%s.p'%n,'wb'))
