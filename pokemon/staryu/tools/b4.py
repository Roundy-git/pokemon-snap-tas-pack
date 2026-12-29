from b3 import *
import itertools
if __name__=='__main__':
    want=[(5,.0814,0),(5,.1605,0),(4,.6523,0),(4,.7559,1),(4,.9993,1),(5,.1229,0)]; jobs=[]
    ws=int(sys.argv[1]); 
    for b_,m,j in want[2*ws:2*ws+2]:
        s=min((s for s in spots(b_) if s[1]==j),key=lambda s:abs(s[0]-m)); h=math.atan2(s[3][0]-s[4][0],s[3][2]-s[4][2]); z=azs(b_,s[0]); c=[z[k][0] if k in z else h for k in (1,2,3)]
        for k in itertools.product((0,1,2),repeat=3):
            if 1 not in k or k[2]!=1 and k[1]!=1: continue
            if any(abs(wr(c[i]-h))>=.7 for i in range(3) if k[i]==1): continue
            jobs+=[(b_,s,k,[x-.25 for x in c],[x+.25 for x in c],q,2.) for q in range(3)]
    with mp.Pool(2) as p: r=p.map(job2,jobs,1)
    B={}
    for x in r:
        k=(x[1],round(x[2][0],4),x[2][1],x[3])
        if k not in B or x[0]>B[k][0]: B[k]=x
    L=sorted(B.values(),key=lambda a:-a[0]); pickle.dump(L,open('b4_%d.p'%ws,'wb'))
    for x in L[:12]: v=x[4]; print(round(x[0]),x[1],'m%.4f j%d J%.0f'%(x[2][0],x[2][1],x[2][5]),x[3],'lat%.2f phi%.2f az %s d %s view %.2f %.2f'%(v[0],v[1],[round(a%6.2832,2) for a in v[14:17]],[round(a) for a in v[17:20]],v[6]%6.2832,v[7]),'clr',x[7][3::5],x[8])
