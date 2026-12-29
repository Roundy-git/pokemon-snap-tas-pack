import sys; sys.path.insert(0,'/root/w/t'); from lib import *
import time
e=B('d',secs=300); e.step(); e.load(O+'r0.st'); last=None; t=time.time(); cd=0; i=0
c=lambda v:int(max(-80,min(80,v)))
while time.time()-t<100:
    m=e.mew(); E=e.cam()[:3]; T=[e.rf(0x80382C1C+4*k) for k in range(3)]; i+=1
    P=m['pos'] if not m['hid'] else [0,120,500]
    a=[T[k]-E[k] for k in range(3)]; b=[P[k]-E[k] for k in range(3)]
    ey=(math.atan2(b[0],b[2])-math.atan2(a[0],a[2])+math.pi)%(2*math.pi)-math.pi
    ep=math.atan2(b[1]+math.hypot(b[0],b[2])*.12,math.hypot(b[0],b[2]))-math.atan2(a[1],math.hypot(a[0],a[2]))
    fire=not m['hid'] and cd<=0 and abs(ey)<.1 and '(X)' in m['an'] and 'flee' not in m['an'] and i%2==0
    e.step('A' if fire else '',c(-ey*300),c(ep*300)); cd-=1
    if fire: cd=24
    k=(m['an'],m['hid'],m['h1'],m['h2'],e.bub()['hid'])
    if k!=last: print(i,k,[round(v) for v in m['pos']],flush=True); last=k
    if i%400==0: e.shot(O+'d%d.png'%i)
    if m['h1']==0 and last and not getattr(e,'p2',0): e.p2=1; e.save(O+'p2.st')
    if m['h2']==0 and not getattr(e,'p3',0): e.p3=1; e.save(O+'p3.st'); e.pi=i
    if getattr(e,'p3',0) and i>e.pi+700: break
e.close()
