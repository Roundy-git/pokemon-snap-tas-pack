# cmpr.py rec start : replay the ride in the simulator from the world file of the start state and list differences
from ride import *
rf,s=sys.argv[1:3]; R=pickle.load(open(rf+'.rec','rb'))
try: w=ldb(open('st/%s.wb'%s,'rb').read())
except FileNotFoundError: z=pickle.load(open('st/%s.p'%s,'rb')); q=St(); C.memmove(C.byref(q),z[1],C.sizeof(q)); w=world(q)
L=[]
for a in sys.argv[3:]:
    if a.endswith('.p'): L+=pickle.load(open(a,'rb'))
    else: L+=[(0,0,0)]*int(a)
r=R[0]; D={}
for u in L:
    wstep(w,*u); k=100000+w.c.t
    if k not in r or r[k][1]>.02: continue
    for i in range(6):
        v=w.v[i]; x=r[k][2][i]; a=GA.get(x[10],-1) if i<3 else x[1]; d=(round(x[3][0]-v.x,1),round(x[3][1]-v.y,1),round(x[3][2]-v.z,1),round(x[4]-v.yaw,2),a,v.an,round(x[2]-v.at,1)); D.setdefault(i,[]).append((w.step,SN[v.st],d))
for i in D:
    bad=[q for q in D[i] if (max(abs(c) for c in q[2][:3])>1 or q[2][4]!=q[2][5]) and q[1]!='HID']; print(NMN[i],len(D[i]),'bad',len(bad),bad[:3],bad[-1:])
