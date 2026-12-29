# how big does each animation make a dancer? (one Jigglypuff at the dancer's near spot, any direction it faces)
import sys; A_=list(sys.argv); sys.argv=['x','rec_b4.p','b4','0']
from j12 import *
LEN={1:180,2:120,3:120,4:100,5:160,6:220,7:60}
def px(a,t,pos,yaw,e):
    s,m=compose('cave',4,[dict(id=39,anim=a,time=float(t),pos=pos,yaw=yaw,spec=0,pose=0)],e); at=(pos[0],pos[1]+35,pos[2]); r=fast(s,e,at,m); return r.tot[0]
if __name__=='__main__':
    a=int(A_[1]); st_=int(A_[2]); e=eyeT(.405,4980); pos=(-887.,-905.,-523.); L=[(39,a,float(t)) for t in range(0,LEN[a],st_)]
    t0=time.time(); poses(L,'cave'); O=[]
    face=math.atan2(e[0]-pos[0],e[2]-pos[2])
    for _,_,t in L:
        for k in range(12): O.append((px(a,t,pos,face+k*math.pi/6,e),t,k*30))
    O.sort(reverse=True); print(a,'%.0fs'%(time.time()-t0),'median',int(np.median([o[0] for o in O])),O[:6],flush=True)
