# fitw.py state plan n : fit the simulator's start world to n steps of game reads (reads can be half finished: before the push, or one step old)
from feed import *
n,f,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,*r[1:4]); L=(L+[(0,0,0)]*200)[:N]
g=G('ft'+n,55); g.load(n); of=OFFW[5]; k=0; RD=[]; t0=g.z.t
while k<N:
    u=L[k]; m=g.step(bn(u[0]),*u[1:]); k+=m
    if m==1: RD.append((g.z.t-t0,[(AK[a['an']],a['at'],a['x']-of[0],a['z']-of[1],a['yaw']) for a in mons3(g)]))
    if g.z.t-t0!=k: print('off step',k,g.z.t-t0); k=g.z.t-t0
g.e.close(); import collections
pickle.dump(RD,open('reads_%s.p'%n,'wb')); PR=((C.c_float*2)*len(w.v)).in_dll(VL,'PRE'); od=sorted(range(len(w.v)),key=lambda i:w.v[i].seq)
def run(o,full=False):
    q=cpw(w)
    for c,i in enumerate(od): q.v[i].x+=o[3*c]; q.v[i].z+=o[3*c+1]; q.v[i].yaw+=o[3*c+2]
    H=[[(v.x,v.z,v.yaw,v.x,v.z) for v in q.v]]
    for u in L: wstep(q,*u); H.append([(v.x,v.z,v.yaw,PR[i][0],PR[i][1]) for i,v in enumerate(q.v)])
    s=0; E=[]
    for t,M in RD:
        e=[]
        for c,a in enumerate(M):
            i=od[c]; A=H[t][i]; B=H[t-1][i]; d=min(math.hypot(a[2]-x,a[3]-y) for x,y in ((A[0],A[1]),(A[3],A[4]),(B[0],B[1]))); y=min(abs((a[4]-x[2]+math.pi)%(2*math.pi)-math.pi) for x in (A,B)); s+=min(d,6)+min(20*y,4); e.append((round(d,1),round(y,2)))
        E.append((t,e))
    return (s/len(RD),E) if full else s/len(RD)
b=[0]*9; sb=run(b); print('start',round(sb,3)); s0=sb; rg=random.Random(1); t0=time.time()
if len(sys.argv)>4 and sb>.05:
    while time.time()-t0<float(sys.argv[4]):
        sg=rg.choice([2,.7,.2,.05]); q=list(b)
        for j in rg.sample(range(9),rg.randint(1,3)): q[j]+=rg.gauss(0,sg*(.03 if j%3==2 else 1))
        s=run(q)
        if s<sb: b,sb=q,s
    print('fit',round(sb,3),[round(x,2) for x in b])
    for c,i in enumerate(od): w.v[i].x+=b[3*c]; w.v[i].z+=b[3*c+1]; w.v[i].yaw+=b[3*c+2]
    open('st/w_%sf.wb'%n,'wb').write(bytes(w)); b=[0]*9
for t,e in run(b,True)[1]:
    if t%4==0 or max(x[0] for x in e)>.5: print(t,e)
