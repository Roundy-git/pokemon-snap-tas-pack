# signed difference game-sim with states, from saved reads
from feed import *
n,wn,f,a,b=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%wn,'rb').read()); w.nrand=0; L,z=steps(w,*r[1:4]); L=(L+[(0,0,0)]*200); RD=dict(pickle.load(open('reads_%s.p'%n,'rb'))); PR=((C.c_float*2)*len(w.v)).in_dll(VL,'PRE'); od=sorted(range(len(w.v)),key=lambda i:w.v[i].seq); q=cpw(w)
B=None
for t in range(1,b+1):
    q0=cpw(q); wstep(q,*L[t-1])
    if t<a or t not in RD: continue
    o=[]
    for c,i in enumerate(od):
        m=RD[t][c]; v=q.v[i]; v0=q0.v[i]
        o.append((SN[v.st][:4],round(v.at,1),round(m[1]-v.at,1),'G',round(m[2],1),round(m[3],1),'S',round(v.x,1),round(v.z,1),'pre',round(PR[i][0],1),round(PR[i][1],1)))
    print(t); [print('   ',*x) for x in o]
