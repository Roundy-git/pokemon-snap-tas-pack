from real import *
import real
real.ANI=[(a,float(x)) for a in(0,1) for x in np.arange(0,80,4.)]
ANI=real.ANI
EY=np.load('EY.npy'); secs=float(sys.argv[1]); R=pickle.load(open(sys.argv[2],'rb')); n=int(sys.argv[3])
if __name__=='__main__':
    poses([(121,a,t) for a,t in ANI],5)
    B=(pickle.load(open('res_a.p','rb'))+pickle.load(open('res_b.p','rb')))
    B.sort(key=lambda r:-r[0]); real.T0=float(sys.argv[5])
    def go(a):
        real.INIT=(B[a[4]-100][0],*B[a[4]-100][1:6]); return real.opt(a)
    J=[(EY,R[i%n][1],R[i%n][2],secs,100+i,0) for i in range(4)]
    globals()['go']=go
    with mp.get_context('fork').Pool(4) as p: Q=[r for r in p.map(go,J,1) if r]
    Q.sort(key=lambda r:-r[0]); pickle.dump(Q,open(sys.argv[4],'wb'))
    for r in Q:
        eye=EY[r[1]]-OFF6; f=[float(np.arctan2(*(eye-(PT[k+1][r[2][k]]-OFF6))[[0,2]])) for k in range(3)]; (s,m),o=scene(eye,r[2],r[3],[x+y for x,y in zip(f,r[4])]); q=fast(s,eye,at_of(eye,*r[5]),m)
        print(r[0],EY[r[1]].round(),r[2],r[3],[round(x,2) for x in r[4]],[round(float(x),3) for x in r[5]],o,r[7],'size',q.size,'pose',q.posepts,'same',q.same,'clr',list(q.clr)[:3],'tot',list(q.tot)[:3])
