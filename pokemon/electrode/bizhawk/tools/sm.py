# smooth-stick run from tun700. usage: sm.py tag 'json list of params'
import sys,json; sys.path[:0]=['/tmp/w/bz','/tmp/w/emu']; from biz import *; import math,pickle
from bot import T2,wrap
F0=pickle.load(open('/tmp/w/bz/pre.p','rb'))[1]; M=0x80366BA4; PH=0x800B0598; AP=(-15.67,-10,1132.83)
class Run:
    def __init__(s,tag): s.e=Biz(tag); s.e.f=0
    def cam(s):
        e=s.e; c=e.w(0x80382C30); E=[e.rf(c+0x3c+4*i) for i in range(3)]; A=[e.rf(c+0x48+4*i) for i in range(3)]; d=[A[i]-E[i] for i in range(3)]; return E,math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20)))
    def go(s,p,shots={},state='/srv/bz/w/tun700.State'):
        e=s.e; e.load(state); n0=e.n; T=T2(e); X=Y=0.; f=700.; L=[]; thr=None; hist=[]; ph0=e.rd(PH,8*0x3a0); A=p.get('A',998); st={}; k=0
        slew=p.get('slew',5); mx=p.get('mx',50); u=None
        def law(err,r,m,ff=0.):
            d=math.copysign(min(m,math.sqrt(2*2.2*abs(err)/r)),err); return d+ff
        while f<A+12:
            E,yaw,pit=s.cam(); f=(e.w(0x80040CF4)-F0)/2; b=[]; wx=wy=0.
            pp=e.w(M+8); m=(e.w(pp) if pp>>24==0x80 else -9)+e.rf(M)
            if f<p['X']: b.append('R')
            zf=p.get('Z',935)
            if thr is None or f<thr+2:
                if f>737:
                    q=T.solve(dict(eye=E),[AP[0],AP[1]+p.get('dy',60),AP[2]])
                    if q:
                        cy,cp=T.cur(dict(eye=E)); ey=wrap(q[0]-cy); ep=q[1]-cp; st['ce']=(round(ey,3),round(ep,3))
                        wx=-law(ey,.0006,40); wy=-law(ep,.0006,40)
                        if abs(ey)<.012: wx=0
                        if abs(ep)<.012: wy=0
                if thr is None and f>=p.get('T',829): thr=f; st['at']=st.get('ce')
                if thr is not None and f<thr+2: b.append('B')
            elif f<zf:
                if f>=p.get('L',832):
                    ey=wrap(p['yaw']-yaw); wx=-law(ey,.0003,mx) if abs(ey)>.03 else 0.
            elif f>=zf:
                b.append('Z')
                if f>=zf+p.get('zw',8):
                    ey=wrap(p['yaw']-yaw); ep=p['pit']-pit
                    # drift of the view from the cart turning = seen change minus what the stick did
                    if hist: dr=wrap(yaw-hist[-1][0])+.0003125*hist[-1][1]; st['dr']=.85*st.get('dr',0)+.15*(dr if abs(dr)<.02 else 0)
                    wx=max(-mx,min(mx,-law(ey,.0003125,mx)+st.get('dr',0)/.0003125)); wy=-law(ep,.0001875,30)
                    if abs(ep)<.0012: wy=0
                hist.append((yaw,X if abs(X)>=7 else 0))
                if p['A']<=f<p['A']+1.5: b.append('A')
            X+=max(-slew,min(slew,wx-X)); Y+=max(-slew,min(slew,wy-Y)); x=int(round(X)); y=int(round(Y))
            if abs(x)<4: x=0
            if abs(y)<4: y=0
            L.append((f,round(m,5),round(e.rf(M+4),3),[round(v,1) for v in E],round(yaw,5),round(pit,5),x,y,' '.join(b)))
            e.step(' '.join(b),x,-y); 
            if k in shots: e.shot(shots[k])
            k+=1
        n=e.rd(PH,8*0x3a0); ph=[n[i*0x3a0:(i+1)*0x3a0] for i in range(8) if n[i*0x3a0:(i+1)*0x3a0]!=ph0[i*0x3a0:(i+1)*0x3a0]]
        return dict(p=p,L=L,ph=ph,thr=thr,at=st.get('at'),log=e.log[n0:])
if __name__=='__main__':
    r=Run(sys.argv[1]); O=[]; t0=time.time()
    for p in json.loads(sys.argv[2]):
        O.append(r.go(p)); pickle.dump(O,open('/tmp/w/bz/%s.p'%sys.argv[1],'wb'))
        if time.time()-t0>float(sys.argv[3]): break
    r.e.close()
