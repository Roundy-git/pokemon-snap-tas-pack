import sys; sys.path.insert(0,'/root/w/t'); from libj import *
import time
e=J('fj'); e.step(); e.load(O+'jp2.st')
for _ in range(420): e.step()
print(e.mew()); cd=0; i=0; t=time.time(); done=set(); z=0; cur=None
c=lambda v:int(max(-80,min(80,v)))
def want(m):
    if m['hid']: return None
    a=m['an']; h=(m['h1'],m['h2'])
    if h==(3,3) and 'flee' not in a: return '1 first barrier up'
    if h==(0,3) and 'flee' in a: return '2 first barrier just broken, fleeing'
    if h==(0,3) and 'appear' in a: return '3 second barrier up'
    if h==(0,0) and 'flee' in a: return '4 second barrier just broken, fleeing'
    if h==(0,0) and '(X)' not in a: return '5 no barrier'
e.log=[]
while time.time()-t<95:
    m=e.mew(); i+=1; w=want(m)
    if cur or (w and w not in done):
        if not cur: cur=w; z=0; done.add(w)
        z+=1; er=e.track('Z A' if z>=26 and z%8==0 and (abs(e_[0])<.08) else 'Z') if z>1 else e.track('Z'); e_=er
        if e.cnt()>=len(done): e.shot(O+'jf%d.png'%len(done)); print(i,cur,m['an'],e.photo(e.cnt()-1)[1],flush=True); cur=None
        elif z>130: print('missed',cur); cur=None
        continue
    if len(done)==5: break
    E=e.cam()[:3]; T=[e.rf(0x80382C1C+4*k) for k in range(3)]
    P=m['pos'] if not m['hid'] else [0,120,500]
    a=[T[k]-E[k] for k in range(3)]; b=[P[k]-E[k] for k in range(3)]
    ey=(math.atan2(b[0],b[2])-math.atan2(a[0],a[2])+math.pi)%(2*math.pi)-math.pi
    ep=math.atan2(b[1]+math.hypot(b[0],b[2])*.12,math.hypot(b[0],b[2]))-math.atan2(a[1],math.hypot(a[0],a[2]))
    fire=not m['hid'] and cd<=0 and abs(ey)<.1 and '(X)' in m['an'] and 'flee' not in m['an'] and i%2==0
    e.step('A' if fire else '',c(-ey*300),c(ep*300)); cd-=1
    if fire: cd=24
for k in range(40): e.step()
e.save(O+'jf.st'); e.shot(O+'jf0.png'); e.close()
