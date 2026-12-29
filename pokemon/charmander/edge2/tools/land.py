from photo import *
from pen import pen
def fpl(s,P_):
    v,T,b=evalx(s,P_)
    if v<=0: return 0
    B=0
    for k in range(4):
        M=mons(b[0]); E=eyeS(b); w,o=pano(E,M)
        if w>0 and o[2]>-.39: B=max(B,w-pen(E,M,b[0]['a'][:b[0]['na']]))
        cr.run(b,1)
    return B
def jb(a): return fpl(np.frombuffer(a[0],cr.SM).copy(),a[1])
if __name__=='__main__':
    for n in sys.argv[1:]:
        r=pickle.load(open(n+'.p','rb')); p=r[2][0]; J=[]
        for dT in(-2,-1,0,1,2):
            for i in range(-6,7):
                for j in range(-6,7): J.append((r[4],[(p[0]+dT,p[1]+i*.002,p[2]+j*.002)]))
        with mp.get_context('fork').Pool(4) as pool: V=np.array(pool.map(jb,J,chunksize=20)).reshape(5,13,13)
        print(n,p,'best per throw step',[int(x.max()) for x in V],'share above 6780',[round(float((x>6780).mean()),2) for x in V]); print((V[2]/10).astype(int))
