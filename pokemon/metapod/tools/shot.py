import sys
from live import *
from aimz import sc,pose_of,scoreq
sys.path.insert(0,'/srv/bz/score')
def photo(g,b='R'):
    g.e.step(('Z A '+b).strip()); g.e.step(('Z A '+b).strip())
    for _ in range(6): g.e.step(('Z '+b).strip())
    return bytes(g.e.rd(0x800B0598,0x3a0))
def shoot(g,log,name,back=3,rng=range(-2,3),b=''):
    """ride the plan, stop back steps before its end, photo at every step around it"""
    from score import prun
    for u in log[len(g.S.log):len(log)-back]: g.do(*u)
    g.save(name); O=[]
    for k in rng:
        g.load(name)
        for j in range(back+k): g.do(*(log[len(log)-back+j] if j<back else (0x2000,0,0)))
        m=g.ms(); B=photo(g,b); O.append((k,B,m,g.err()[1],g.S.z.eye[:],g.S.yaw(),scoreq(g.S)))
    R=prun([o[1] for o in O],n=1)
    return [(q['score'],o,q) for o,q in zip(O,R)]
if __name__=='__main__':
    A=pickle.load(open(sys.argv[3],'rb')); o=A[int(sys.argv[4])]; log=o[3]; g=Live('sh%s'%sys.argv[1],115); r=shoot(g,log,sys.argv[5])
    for s,o_,q in r: k,B,m,e,E,y,ss=o_; f=struct.unpack('>8f',B[:32]); t=[f[5+i]-f[2+i] for i in range(3)]; print('plan',o[0],'adt',k,'=> GAME',s,'sim',ss,q['clr'][:4],[round(x[1],1) for x in m],'eye',[round(x,1) for x in f[2:5]],'sim eye',[round(x,1) for x in E],'view',[round(x,3) for x in (math.atan2(t[0],t[2]),math.asin(t[1]/math.sqrt(sum(x*x for x in t))))],[round(x,3) for x in y],'odd',g.odd,flush=True)
    pickle.dump((log,r),open(sys.argv[5]+'.r','wb')); g.e.close()
