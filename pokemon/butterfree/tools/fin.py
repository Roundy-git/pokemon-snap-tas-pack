from solve2 import *
import numpy as np
S0=2230
def bell(n): 
    w=np.array([min(i+1,n-i,5) for i in range(n)],float); return np.cumsum(w)/w.sum()
def third(r):
    r.load('/srv/bz/w/L2_0.State'); aimpx(r,-9,.02,308-284-4)
    while r.steps()-S0<308: r.step()
    r.step('B')
def go(r,nR,px,ys,n,zs,log=None):
    """after throw 3: R for nR steps, cursor px (- = right), pitch units ys (total stick y) over n steps, zoom at step zs"""
    st=r.steps()-S0; prof=bell(n); a=ay=0; i=0; P=-px; r0=st
    while r.steps()-S0<zs:
        x=y=0
        if i<n:
            k=int(round(P*prof[i]))-a; k=max(0,min(4,k)); a+=k; x=16*k+2 if k else 0; y=int(round(ys*prof[i]))-ay; y=max(0,min(78,y)); y=0 if y<6 else y; ay+=y
        sstep(r,'R' if i<nR else '',x,y); i+=1
    return a-P,ay-ys
if __name__=='__main__':
    w,nR,px,ys,n,zs=int(sys.argv[1]),*map(int,sys.argv[2:7]); r=Thr('l%d'%w,70); third(r); r.save('/srv/bz/w/T3_%d.State'%w); print(w,'left over',go(r,nR,px,ys,n,zs),'step',r.steps()-S0,flush=True); o=[]
    for i in range(45):
        r.step('Z'); v=r.view(); a=r.abc(); o.append((i,r.steps()-S0,round(v[0],3),round(v[1],3),[round(z) for z in v[2]],round(a['A']['t'],1),round(a['C']['p'][1]),round(a['C']['t'],1)))
        if i==44 or r.steps()-S0==357: break
    for z in o[::3]+o[-1:]: print(w,*z)
    r.e.close()
