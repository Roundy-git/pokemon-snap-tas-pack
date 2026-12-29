# ex.py : a test sequence of throws, planned in the simulator
from toss import *
def jj(a): return toss(wb(a[0]),*a[1:])
if __name__=='__main__':
    w=wb(open('st/w_d0.wb','rb').read()); w.nrand=0; A=[]
    with mp.Pool(4) as p:
        for k,x,z,wt in [(0x8000,-380,-1700,0),(0x8000,-480,-1080,0),(0x4000,None,2,170),(0x4000,None,1,0)]:
            if x is None: # ball beside / at a Growlithe
                q=cpw(w); 
                for _ in range(wt+60): wstep(q,0,0,0)
                v=q.v[z]; x,zz=(v.x+110,v.z-20) if z==2 else (v.x,v.z)
            else: zz=z
            R=p.map(jj,[(bytes(w),k,x,zz,6,s,(1,0,2)) for s in range(4)]); b=min(R,key=lambda q:q[0]); a=list(b[1]); a[6]=wt; A.append(tuple(a)); _,w=steps(w,[tuple(a)]); print(b,wt,dsc(w))
    A_=(0,A,0,260); pickle.dump(A_,open('ex.p','wb'))
