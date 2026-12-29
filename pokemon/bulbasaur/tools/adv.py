from rate import *; import multiprocessing as mp,glob
QS=[1.26,1.29,1.32,1.35,1.38,1.41,1.44]
def go(a):
    M,q=a; return cam(M,q-.012,q+.012,0,.25,85.3,114.7,200,250)
if __name__=='__main__':
    J=[];N=[]
    for f in sorted(glob.glob(sys.argv[1])):
        for i,o in enumerate(pickle.load(open(f,'rb'))):
            F=[l for l in o['L'] if len(l['m'])==3 and all(AI.get(m['anim'])==9 for m in l['m'])]
            if not F: continue
            M=mm(F[-1],AI); k=min(range(3),key=lambda k:M[k][1]); best=[]
            for tt in(103,107):
                D=[(m[0],m[1],m[2],9,(m[4]+tt-M[k][4])%176) for m in M]
                for q in QS: J.append((D,q)); N.append((f[3:-2]+'_%d'%i,(o['x'],o['z']),tt,q))
    with mp.Pool(4) as p: r=p.map(go,J,4)
    from collections import defaultdict
    R=defaultdict(dict)
    for n,(s,b) in zip(N,r): R[n[0],n[1]][n[3]]=max(R[n[0],n[1]].get(n[3],(0,None)),(s,None if b is None else tuple(b)),key=lambda a:a[0])
    for k,v in R.items(): print(k[0],'(%.0f,%.0f)'%k[1],{q:round(v[q][0]) for q in QS})
    b=max(((v[q][0],v[q][1]) for v in R.values() for q in QS),key=lambda a:a[0]); show(*b)
