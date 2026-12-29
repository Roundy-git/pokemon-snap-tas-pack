# take.py state zfile tag : throws and photo in the real game, photo scored by the game's scorer
from rl2 import *; sys.path.insert(0,'/srv/bz/score'); from score import prun
from real import bn
def lst(w,acts,S):
    """every step's input, taken from the simulator"""
    L=[]; z=cpw(w); 
    def s(b,x,y): L.append((b,x,y)); wstep(z,b,x,y)
    for c,n,x,y,k,r,wt in acts:
        h=0x10 if r else 0
        for _ in range(wt): s(h,0,0)
        if c:
            s(h|c,0,0)
            for _ in range(15): s(h,0,0)
        g_=0
        while z.c.thr>n and g_<60: g_+=1; s(h,0,0)
        for _ in range(n): s(h,x,y)
        while z.c.thr>0: s(h,x,y)
        s(h|k,x,y); s(h,0,0)
    for u in S: s(*u)
    return L,z
def take(g,w,L,pr=1):
    z=cpw(w); i=0; odd=[]; dev=0
    while i<len(L):
        n=g.step(bn(L[i][0]),L[i][1],L[i][2]); 
        if n!=1: odd.append((i,n))
        for _ in range(n): wstep(z,*L[i])
        i+=n
    ms=g.mons(); of=OFFW[g.z.blk]; D=[(round(m['x']-v.x-of[0],1),round(m['z']-v.z-of[1],1),round((m['yaw']-v.yaw+math.pi)%(2*math.pi)-math.pi,2),ANN[m['an']],round(m['at'],1),SN[v.st],round(v.at,1)) for m,v in zip(ms,z.v)]
    g.step('Z'); g.step('Z'); 
    for _ in range(6): g.step('Z')
    b=bytes(g.e.rd(0x800B0598,0x3a0)); return b,D,odd,z,ms
if __name__=='__main__':
    st_,f,tag=sys.argv[1:4]; d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); w.nrand=0; L,zs=lst(w,d['acts'],d['S']); g=G('t'+tag); g.load(st_); b,D,odd,z,ms=take(g,w,L); inp=list(g.inp); g.e.close()
    r=prun([b],n=1)[0]; print(tag,'plan',d['v'],'GAME',r['score'],'same',r['same'],r['clr'][:4],r['tot'][:4],'err',g.err,'odd',odd,'dev',D); pickle.dump(dict(b=b,inp=inp,sc=r,st=st_,plan=d),open('ph_%s.p'%tag,'wb'))
