from g import *
PL=[(-1030,-685),(-567,-2082),(-1103,-1348)]
if __name__=='__main__':
    for lat in(.1,.9):
        q=co.start()
        while q.blk<5: q.cp=lat; co.step(q,0x10,0,0)
        for mm in np.arange(.12,.50,.015):
            while q.m<mm: q.cp=lat; co.step(q,0,0,0)
            o=[]
            z=cpy(q); co.step(z,0,0,0); co.step(z,1,0,0)
            for t in range(0,21,4):
                if t:
                    for _ in range(4): co.step(z,0,0,0)
                if z.di<0: continue
                L=co.landings(z,0xA2,contact=1); 
                for i,(x,zz) in enumerate(PL):
                    d=np.hypot(L[...,0]-x,L[...,2]-zz); d[abs(L[...,1]-312)>3]=1e9; n=int((d<125).sum())
                    if n: o.append((i,t,n))
            print(lat,round(q.m,3),np.round(q.eye[:]),o)
