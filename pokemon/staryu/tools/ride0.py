from rl import *
import struct
e=Biz('ride0',movie='/srv/bz/w/orig.bk2',secs=900); e.step(); menu(e,5); t0=time.time(); lastb=None; L=[]
while time.time()-t0<240:
    e.step('A' if 230<=e.n<=290 and e.n%6==0 else 'R' if len(sys.argv)>1 else '')
    if e.n%2: continue
    if not e.w(0x80366BAC): continue
    b=e.w(e.w(0x80366BAC))
    if b!=lastb:
        lastb=b; c=cart(e); print('BLK',b,e.n,c['T'],off(e),flush=True)
        e.save('/srv/bz/w/R_b%d.State'%b); 
        a=e.w(0x80366BAC)
        while e.w(a+8): a=e.w(a+8)
        while a:
            d=e.w(a+4); sp=e.w(d+0x1c); wp=[e.rf(d+4+4*i) for i in range(3)]
            if sp:
                for k in range(60):
                    i=e.w(sp+0x30*k)
                    if i in(0,0xffffffff) or i>2000: break
                    if i in(120,1033): print('  spawn blk',e.w(a),'id',i,'beh',e.w(sp+0x30*k+4),[round(e.rf(sp+0x30*k+8+4*q),2) for q in range(9)],'path',hex(e.w(sp+0x30*k+0x2c)),'wp',wp)
            a=e.w(a+12)
    P=pokes(e,(120,)); c=cart(e); L.append((c,P,e.rf(0x802D2828)))
    if e.n%60==0: print(e.n,c['T'],c['blk'],round(c['p'],3),[round(v) for v in c['eye']],[(q['beh'],hex(q['st']),round(q['x']),round(q['y']),round(q['z']),round(q['pp'],2),round(q['at'])) for q in P],flush=True)
    if b>=6: break
pickle.dump(L,open('/srv/st/ride0.p','wb')); e.close()
