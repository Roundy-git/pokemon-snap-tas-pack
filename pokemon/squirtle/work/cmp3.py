from gq import *
REC,ZE,S=pickle.load(open(sys.argv[1]+'.rec','rb')); w=W3(); C.memmove(C.byref(w),ZE[0],len(ZE[0])); w.nrand=0; last={}
for u in S:
    wstep(w,*u); t=w.c.t
    if t not in REC or REC[t][1]>.02: continue
    of=OFFW[w.c.blk]
    for i,m in REC[t][2].items():
        v=w.v[i]; dx,dz=m[2][0]-of[0]-v.x,m[2][2]-of[1]-v.z; d=max(abs(dx),abs(dz))
        if abs(m[1]-v.at)>.02 and m[0]==v.an: continue
        k=m[0]==v.an; p=last.get(i,(True,0))
        if k!=p[0] or abs(d-p[1])>float(sys.argv[2]): print(t,NMN[i],SN[v.st],m[0],v.an,round(dx,2),round(dz,2),'at',m[1],v.at); last[i]=(k,d)
