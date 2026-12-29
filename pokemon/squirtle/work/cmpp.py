from aims import *
import struct
for b0,af,tag in (('h_7','aimu_h4.p','hu4'),('h_7','aimt_h1.p','ht1'),('h_7','aims_h4.p','hf4')):
    w=ldb(open('st/%s.wb'%b0,'rb').read()); w.nrand=0; S=pickle.load(open(af,'rb'))['S']+[(0x2000,0,0)]*8; H=runs(w,S); PH=pickle.load(open('PH_%s.p'%tag,'rb'))
    seen=set()
    for b,inp,wt,a in PH:
        if b in seen: continue
        seen.add(b); F=struct.unpack('>%df'%(len(b)//4),b); I_=struct.unpack('>%dI'%(len(b)//4),b)
        o=[]
        for i in range(len(F)-6):
            if abs(F[i]-w.c.eye[0])<80 and abs(F[i+1]-100)<30 and abs(F[i+2]-w.c.eye[2])<90: o.append(i)
        if not o: print(tag,wt,'no',[round(x,1) if abs(x)<1e5 else 0 for x in F[:24]]); continue
        i=o[0]; e=F[i:i+3]; at=F[i+3:i+6]; y,p=angles(e,at)
        d=[(sum(abs(p_-q) for p_,q in zip(e,h.c.eye)),k) for k,h in enumerate(H)]; k=min(d)[1]; h=H[k]; yy,pp=angles(tuple(h.c.eye),tuple(h.c.at))
        print(tag,'wt',wt,'idx',i,'eye',[round(x,1) for x in e],'ang %.3f %.3f'%(y,p),'sim step',k,'d %.2f'%min(d)[0],'ang %.3f %.3f'%(yy,pp),'at',h.v[3].at,'zoom',h.c.zoom,'next',['%.3f %.3f'%angles(tuple(x.c.eye),tuple(x.c.at)) for x in H[k+1:k+3]])
