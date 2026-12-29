import sys; sys.path[:0]=['/srv/bb','/srv/pw/t']
from rl import *
import struct
e=Biz('ride0',movie='/srv/bz/w/orig.bk2',secs=600); e.step(); menu(e,3); t0=time.time(); lastb=None; L=[]
while time.time()-t0<100:
    e.step('R')
    if e.n%2: continue
    if not e.w(0x80366BAC): continue
    b=e.w(e.w(0x80366BAC))
    if b!=lastb:
        lastb=b; c=cart(e); print('BLK',b,e.n,c['T'],off(e),flush=True)
        e.save('/srv/bz/w/R_b%d.State'%b)
        # walk blocks list
        a=e.w(0x80366BAC)
        while e.w(a+8): a=e.w(a+8)
        while a:
            d=e.w(a+4); sp=e.w(d+0x1c); wp=[e.rf(d+4+4*i) for i in range(3)]
            if sp:
                for k in range(60):
                    i=e.w(sp+0x30*k)
                    if i in(0,0xffffffff) or i>2000: break
                    if lastb==1 or i==1: print('  spawn blk',e.w(a),'id',i,'beh',e.w(sp+0x30*k+4),[round(e.rf(sp+0x30*k+8+4*q),1) for q in range(9)],'wp',wp)
            a=e.w(a+12)
    P=pokes(e,(1,)); c=cart(e); L.append((c,P))
    if e.n%120==0: print(e.n,c['T'],c['blk'],round(c['p'],3),[round(v) for v in c['eye']],[(q['beh'],hex(q['anim']),round(q['x']),round(q['y']),round(q['z']),round(q['yaw'],2)) for q in P],flush=True)
pickle.dump(L,open('/srv/bb/ride0.p','wb')); e.close()
