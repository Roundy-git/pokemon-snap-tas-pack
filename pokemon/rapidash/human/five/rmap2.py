# throw at k: when does the right one stop, over a wide aim grid (light stepping)
from hm import *; from shf import plan
tag=sys.argv[1]; k3=int(sys.argv[2]); YW=eval(sys.argv[3]); PT_=eval(sys.argv[4]); h=H('rm'+tag,secs=110); h.load(); P=plan(); T=time.time(); R=[]
for b,x,y in P[:139]: h.step(b,x,y)
h.e.save(W_+'RM'+tag+'.State')
def st():
    e=h.e; o={}
    for x,n in ((P1,'M'),(P3,'R')):
        a=h.ad(x)
        if a: o[n]=AN.get(e.w(e.w(a+0x58)+0x80)&0xffff,0)
    return o
for yw in YW:
    h.load('RM'+tag,139)
    while h.k<k3-18: h.to(yw,PT_[0],'',mx=78,sl=25,gain=500)
    h.e.save(W_+'RN'+tag+'.State'); sv=(h.sx,h.sy)
    for pt in PT_:
        if time.time()-T>74: break
        h.load('RN'+tag,k3-18); h.sx,h.sy=sv
        while h.k<k3: h.to(yw,pt,'',mx=78,sl=25,gain=500)
        a=aimof(h); h.e.step('A',0,0); h.e.step('A',0,0); h.k+=2; M=Rr=None
        while h.k<304:
            h.e.step('',0,0); h.k+=1
            if h.k<k3+8: continue
            s=st()
            if M is None and s.get('M')==5: M=h.k
            if Rr is None and s.get('R')==5: Rr=h.k; break
        R.append((k3,round(a[0],3),round(a[1],3),M,Rr)); print(*R[-1],flush=True)
h.e.close(); pickle.dump(R,open('rm_%s.p'%tag,'wb')); print('%.0f s'%(time.time()-T))
