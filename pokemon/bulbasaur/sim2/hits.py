from sr import *
for f in sorted(glob.glob('pool/*'))[:400]:
    n=f.split('_')[1]; r=pickle.load(open(f,'rb'))
    if not any(a[4]==0x4000 for a in r[1]): continue
    w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,r[1],r[2],r[3]); S=set()
    for k,u in enumerate(L):
        wstep(w,*u)
        for i,v in enumerate(w.v):
            if v.st in(HIT,PEST,FLEE): S.add((i,SN[v.st]))
    print(f,len(L),'nr',w.nrand,S,flush=True)
