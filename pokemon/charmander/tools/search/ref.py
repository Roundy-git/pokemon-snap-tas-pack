from rigm import *
def frames(s,P,span=10):
    """states around the best photo step: [(T,E,M,o)]"""
    v,T,b=evalx(s,P); q=s.copy(); L=[]
    for a in P: AN.dothr(vp(q),arr([a]).ctypes.data_as(dp))
    AN.doaim(vp(q),ct.c_double(.25)); cr.run(q,int(T)-span-int(q[0]['T']))
    for k in range(2*span//2+1):
        M=mons(q[0]); 
        if any(m[4]==8 for m in M):
            E=eyeS(q); w,o=pano(E,M)
            if w>0: L.append((int(q[0]['T']),E,M,o,w))
        cr.run(q,2)
    return L
def tune(L,n=3,top=4):
    """best aim in the game's own scorer over the given frames"""
    L=sorted(L,key=lambda f:-f[4])[:top]; best=(0,)
    G=[(f,f[3][1],f[3][2]) for f in L]; w=.035
    for r in range(3):
        J=[]; I=[]
        for f,y,p in G:
            M=list(f[2]); m=M.pop(int(f[3][3])); M=[m]+M
            for i in range(-n,n+1):
                for j in range(-n,n+1): a=(y+w*i/n,p+w*.7*j/n); J.append(recm(f[1],*a,M)); I.append((f,*a))
        O=prun(J,n=2); K=sorted(zip(O,I),key=lambda z:-z[0]['score'])
        if K[0][0]['score']>best[0]: best=(K[0][0]['score'],K[0][1][0][0],K[0][1][1],K[0][1][2],K[0][0]['clr'][:6],K[0][0]['tot'][:6],K[0][0]['same'])
        G=[k[1] for k in K[:2]]; w*=.4
    return best
if __name__=='__main__':
    s=load(sys.argv[1]); R=distinct(pickle.load(open(sys.argv[2],'rb')),int(sys.argv[3]))
    for r in R: t=time.time(); print('sim %.0f -> game scorer, aim tuned:'%r[0],tune(frames(s,r[1])),'%.0fs'%(time.time()-t),flush=True)
