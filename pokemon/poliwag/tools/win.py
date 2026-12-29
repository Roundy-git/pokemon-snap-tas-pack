import sys,pickle,multiprocessing as mp
import sv,numpy as np,math
from S import r0,r1,q
def pos(Q,l): a=[np.interp(Q,q,c) for c in (r0[0],r0[1],r1[0],r1[1])]; return a[0]+(a[2]-a[0])*l,a[1]+(a[3]-a[1])*l
PT=[(2176,-3602),(2590,-3524),(2464,-3873)]; PT[0]=(2547,-3731); PT=[(2547,-3731),(3047.4,-3743.7),(2848.9,-3982.1)]
def scene(Tp,TL,x,z,ys,dA=0):
    at=lambda s,r:(Tp-s)*r
    return [(2,min(64,at(TL+3,.4)),x,12.,z,ys[0])]+[(0,min(55,at(s,.35)),PT[j][0],0.,PT[j][1],ys[j+1]) for j,s in enumerate((1393,1398.0,1419))]
def bestT(TL,x,z,ys,Qs=np.arange(.387,.414,.004),l=.46,Ts=(1532,1534,1536,1538)):
    B=(0,)
    for Tp in Ts:
        m=scene(Tp,TL,x,z,ys); ey=100+15*math.cos(2*math.pi*(Tp-1502)/240)
        for Q in Qs:
            X,Z=pos(Q,l); a=math.atan2((x+2547)/2-X,(z-3731)/2-Z); b=sv.opt((X,ey,Z),m,y=a,p=.5,w=.16,n=3)
            if b[0]>B[0]: B=(b[0],Tp,round(float(Q),3),round(b[1],3),round(b[2],3),b[3])
    return B
def j(a): TL,x,z=a; return a,[bestT(TL,x,z,ys) for ys in ((4.75,5.72,1.33,6.13),(.5,1.5,5,3.6),(2.5,2.6,2.4,.8))]
if __name__=='__main__':
    print([round(a[1],2) for a in scene(1536,1394,0,0,(0,0,0,0))],'should be 55.6 50 48.3 40.9')
    G=[(TL,2540+8*i*1.0+u*.85*0,-3650+j_) for TL in (1390,1391,1392,1393,1394,1396) for i in (-3,0,3) for j_ in (-20,0) for u in (0,)]
    with mp.Pool(4) as p:
        for a,r in p.imap(j,G): print(a,[(round(b[0]),*b[1:3],b[5]) for b in r],flush=True)
