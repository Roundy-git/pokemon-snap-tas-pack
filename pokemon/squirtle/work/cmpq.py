import sys; from gq import *
REC,ZE,L=pickle.load(open(sys.argv[1]+'.rec','rb')); W_={}
z=ldb(ZE[0]); W_[z.c.t]=cpw(z)
for u in L[:len(ZE)-1]: wstep(z,*u); W_[z.c.t]=cpw(z)
P={}
for t in sorted(REC):
    if t not in W_: continue
    bl,er,M,I=REC[t]; w=W_[t]; 
    if er>.02 or t%2 and '-a' not in sys.argv: continue
    of=OFFW[w.c.blk]
    for i,v in enumerate(w.v):
        m=M.get(i); 
        if m is None: k=(SN[v.st],'none')
        else: k=(SN[v.st],m[0],v.an,'ok' if abs(m[1]-v.at)<.02 or v.st==HID else 'at')
        d=None if m is None else (round(m[2][0]-of[0]-v.x,1),round(m[2][1]-v.y,1),round(m[2][2]-of[1]-v.z,1))
        if P.get(i)!=k and k[0] not in('SWIM','HID','RND','WALKC'): print(t,NMN[i],k,'d',d,'at',m and m[1],v.at,'yaw',m and round(m[3],2),round(v.yaw,2)); P[i]=k
