from b5 import *
C.setph.argtypes=[d_,d_]
def job4(a): C.setlat(a[0]-.02,a[0]+.02); C.setph(a[1],.04); r=job3(a[2:]); C.setlat(0,1); return a[0],a[1],r[0],r[4][19]
if __name__=='__main__':
    b_,m,j=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); lats=[float(x) for x in sys.argv[4].split(',')]
    a0,k=min((v for kk,v in SP.items() if kk[0]==b_ and kk[1]==m),key=lambda v:0); s=min((s for s in spots(b_) if s[1]==j),key=lambda s:abs(s[0]-m)); phs=[3.6,3.8,4,4.2,4.4,4.6,4.8,5.0,5.2]
    with mp.Pool(4) as p: r=p.map(job4,[(la,ph,b_,s,(0,0,1),[a0-.04]*3,[a0+.04]*3,q,.8,k) for la in lats for ph in phs for q in range(4)],1)
    for la in lats: print(m,'lat',la,[(ph,round(max(x[2] for x in r if x[0]==la and x[1]==ph)),round(max((x for x in r if x[0]==la and x[1]==ph),key=lambda x:x[2])[3])) for ph in phs],flush=True)
