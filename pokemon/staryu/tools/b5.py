from b3 import *
import itertools
SP={(4,.9993,1):(4.945,1.4e-4),(5,.0814,0):(4.48,4.5e-4),(5,.1229,0):(4.13,6e-4),(5,.1605,0):(3.84,6.5e-4),(4,.7559,1):(4.45,0),(4,.6523,0):(4.17,2e-4)}
C.setks.argtypes=[d_]
def job3(a): C.setks(a[-1]); return job2(a[:-1])
if __name__=='__main__':
    jobs=[]
    for (b_,m,j) in list(SP)[int(sys.argv[1])::3]:
        a0,k=SP[b_,m,j]; s=min((s for s in spots(b_) if s[1]==j),key=lambda s:abs(s[0]-m))
        for kk in ((0,1,1),(2,1,1),(0,0,1),(2,0,1),(0,2,1),(2,2,1),(0,1,0),(1,1,1)):
            if b_==4 and m<.9 and kk[1]==1: continue
            jobs+=[(b_,s,kk,[a0-.05]*3,[a0+.05]*3,q,2.,k) for q in range(4)]
    with mp.Pool(4) as p: r=p.map(job3,jobs,1)
    B={}
    for x in r:
        k=(x[1],round(x[2][0],4),x[2][1],x[3])
        if k not in B or x[0]>B[k][0]: B[k]=x
    L=sorted(B.values(),key=lambda a:-a[0]); pickle.dump(L,open('b5_%s.p'%sys.argv[1],'wb'))
    for x in L: v=x[4]; print(round(x[0]),x[1],'m%.4f j%d J%.0f'%(x[2][0],x[2][1],x[2][5]),x[3],'lat%.2f phi%.2f az %s d %s view %.2f %.2f'%(v[0],v[1]%6.2832,[round(a%6.2832,2) for a in v[14:17]],[round(a) for a in v[17:20]],v[6]%6.2832,v[7]),'clr',x[7][3::5],x[8])
