import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from ds import *
from t1 import L
def fixu(s,verbose=True):
    ws,U_,RD,_=pickle.load(open('/srv/arc/cmp_%s.p'%s,'rb')); U0=[(b&~0xC000 if not b&0x2000 else b,x,y) for b,x,y in U_]
    k1={}; 
    for r in RD: k1.setdefault(r[1],r[0])
    T=[(k1[i],0x8000 if 'A' in L[i][0] else 0x4000) for i in k1 if L[i][0].split() and L[i][0].split()[0] in('A','B') and 'Z' not in L[i][0]]
    for i in k1:
        if 'C_Down' in L[i][0]: j=k1[i]-1; U0[j]=(U0[j][0]|4,*U0[j][1:]); print('flute',i,k1[i])
    w=wb(ws); ZS=[cpw(w)]; U=list(U0); k0=0
    for k,b in T:
        while len(ZS)<=max(0,k-4): wstep(w,*U[len(ZS)-1]); ZS.append(cpw(w))
        best=None
        for d in (0,-1,1,-2,2,3):
            j=k-1+d
            if j<len(ZS)-1 or j>=len(U): continue
            V=list(U); V[j]=(V[j][0]|b,*V[j][1:]); z=cpw(ZS[-1]); e=0; n=0; thr=0; Z={}
            for q in range(len(ZS)-1,min(j+14,len(V))): r=wstep(z,*V[q]); thr|=(r&0xffff) in(0xA2,0xA3); Z[q+1]=cpw(z)
            if not thr: continue
            for r in RD:
                if j+4<=r[0]<j+14 and r[0] in Z:
                    A=[p[2:] for p in r[4] if p[0]==(0xA3 if b==0x8000 else 0xA2) and p[1]==1]; t=[t for i,t in enumerate(Z[r[0]].it) if Z[r[0]].id[i]==Z[r[0]].nthrow][0]
                    if A: e+=min(math.dist(t.pos[:],a) for a in A); n+=1
            if n and (best is None or e/n<best[0]): best=(e/n,d,V)
        if best: U=best[2]
        if verbose: print('throw',k,hex(b),best and (round(best[0],1),best[1]))
    return ws,U,RD
if __name__=='__main__':
    s=sys.argv[1]; r=fixu(s); pickle.dump((*r,0),open('/srv/arc/cmp_%s.p'%s,'wb'))
