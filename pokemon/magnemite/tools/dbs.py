import sys; sys.path[:0]=['/tmp/w/bz','/tmp/mg']; import os; os.chdir('/tmp/mg')
import o9; from o9 import *
terrain(False); o9.c_double.in_dll(o9.SS,'MARG').value=251.5
na,seed,secs=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); p0=float(np.random.default_rng(seed).choice([.105,.115,.125])); S=Sc((p0,.5,float(np.interp(p0,R_['P'],rH)),0.),SPAWN)
o=dict(OP,Y=1.3); e0=o9.ev
def ev2(S,q,na,o=o):
    v,r=e0(S,q,na,o)
    if v<=-4000: return v,r
    legs=dec(S,q,na,o); n,ld,J,ar,fl=S.run(legs,q[0]); f=[i for i in range(3) if i!=ld]; d=abs(J[f[0]]-J[f[1]])
    if min(J[i] for i in f)<0: return -4000,None
    if d>24: return -1000-min(d,2900),None
    if r is None: return max(v*.05,-900) if v<-200 else v,None
    if v>0 and O3[r[1]][f[0]][5]!=4 or O3[r[1]][f[1]][5]!=4: return -10,None
    return v,r
o9.ev=ev2; o9.LO=-1200; o9.HI=0
q0=None
if len(sys.argv)>4:
    import glob; P=[]
    for f in glob.glob('/tmp/w/bz/dbs_%d_*.p'%na):
        pp,b=pickle.load(open(f,'rb')); P+=[(v,q,pp) for v,q in b if v>4500]
    P.sort(key=lambda r:-r[0]); P=P[:10]; g=P[int(sys.argv[4])%len(P)]; p0=g[2]; S=Sc((p0,.5,float(np.interp(p0,R_['P'],rH)),0.),SPAWN); q0=[r[1] for r in P if r[2]==p0][:3]
B=anneal(S,na,seed,secs,o,n0=2500,it=9000 if q0 is None else 5000,q0=q0,s0=.15 if q0 is None else [.03,.08][seed%2]); pickle.dump((p0,B[:10]),open('/tmp/w/bz/dbs_%d_%d.p'%(na,seed),'wb')); print('##',na,seed,p0,len(B),[int(b[0]) for b in B[:8]])
for v,q in B[:2]: show(S,q,na,o)
