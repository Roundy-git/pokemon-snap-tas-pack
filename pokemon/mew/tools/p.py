import sys; sys.path.insert(0,'/root/w/t'); from lib import *
import time
e=B('p',secs=300); e.step(); e.load(O+'p2.st'); e.log=[]; cd=0; i=0; t=time.time()
c=lambda v:int(max(-80,min(80,v)))
def bs():
    g=e.w(0x8034AB98); p=e.w(g+0x58); return hex(e.w(p+0x80)),e.w(g+0x50)&1,e.w(e.w(p+0x60)+0x1c) if e.w(p+0x60)>>31 else 0
fires=[]
while time.time()-t<90:
    m=e.mew(); E=e.cam()[:3]; T=[e.rf(0x80382C1C+4*k) for k in range(3)]; i+=1
    if m['h2']==0: break
    P=m['pos'] if not m['hid'] else [0,120,500]
    a=[T[k]-E[k] for k in range(3)]; b=[P[k]-E[k] for k in range(3)]
    ey=(math.atan2(b[0],b[2])-math.atan2(a[0],a[2])+math.pi)%(2*math.pi)-math.pi
    ep=math.atan2(b[1]+math.hypot(b[0],b[2])*.12,math.hypot(b[0],b[2]))-math.atan2(a[1],math.hypot(a[0],a[2]))
    fire=not m['hid'] and cd<=0 and abs(ey)<.1 and '(X)' in m['an'] and 'flee' not in m['an'] and i%2==0
    if fire and m['h2']==1: 
        n=len(fires); e.save(O+'pf%d.st'%n); fires.append((i,len(e.log)))
    e.step('A' if fire else '',c(-ey*300),c(ep*300)); cd-=1
    if fire: cd=24
print('fires',fires,'hit at',i,'log',len(e.log))
import pickle; pickle.dump(e.log,open('/root/w/t/base.p','wb'))
# replay each fire state: which throw hits, then Z sweep
for n in range(len(fires)-1,-1,-1):
    e.load(O+'pf%d.st'%n); e.step('A'); hit=None
    for k in range(1,90):
        e.step()
        if e.mew()['h2']==0: hit=k; break
    print('fire',n,'hit after',hit,flush=True)
    if hit: break
for z in range(hit-8,hit+5):
    e.load(O+'pf%d.st'%n); e.step('A')
    for k in range(1,hit+16): e.step('Z' if k>=z else '')
    m=e.mew(); print('Z at',z-hit,'h2',m['h2'],'barrier',bs(),flush=True)
e.close()
