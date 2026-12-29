from aim import *
tag=sys.argv[1]; back,R=pickle.load(open('aim_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%tag,'rb').read()); w.nrand=0; PH=pickle.load(open('PH_%s.p'%tag,'rb'))
for k in sorted({p[2] for p in PH}):
    S=seq(R[k][0][1],back); print(k,[(d,runa(w,S+[(0x2000,0,0)]*d if d>=0 else S[:d]).c.t,ev(runa(w,S+[(0x2000,0,0)]*d if d>=0 else S[:d]),False),round(runa(w,S+[(0x2000,0,0)]*d if d>=0 else S[:d]).c.eye[0],2)) for d in range(-4,4)])
    for b,i,k_,wt in PH:
        if k_==k: f=struct.unpack('>232f',b); print('   game',wt,round(f[2],2),[round(f[j],1) for j in (9,15,21)])
