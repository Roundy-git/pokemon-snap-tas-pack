from lib import *; import pg,time
from gmap import ground
tag=sys.argv[1]; ty,tp=map(float,sys.argv[2:4]); t0=time.time()
e=Biz('tw'+tag); e.step(); e.load('/srv/bz/w/rivb_3.8.st'); fw(e,0x80366BA8,0.)
def view():
    idx,wp,E,A=pos(e); d=[a-b for a,b in zip(A,E)]; n=sum(q*q for q in d)**.5; return E,np.arctan2(d[0],d[2]),np.arcsin(d[1]/n)
def aim(b):
    E,yw,pt=view(); ey=(ty-yw+np.pi)%(2*np.pi)-np.pi; ep=tp-pt; e.step(b,int(np.clip(-ey*700,-80,80)),int(np.clip(ep*400,-70,70)))
for i in range(200):
    if sum(prog(e)[:2])>=3.972: break
    if i<45: e.step('R')
    else: aim('R')
S='/srv/bz/w/tw_%s.st'%tag; e.save(S); print('state',prog(e),time.time()-t0,view()[1:],flush=True)
def P2(): 
    r=[r for r in pg.pokes(e,[137]) if r['beh']==2][0]; return hex(r['anim'])
for thr,cd in ((3.985,0),(3.985,-1),(3.985,-2),(3.988,0),(3.988,-1),(3.988,-2)):
    if time.time()-t0>85: break
    e.load(S); w=0; q=None; k=0; pre=None
    # find throw tick deterministic
    for i in range(40):
        p=sum(prog(e)[:2]); fire=p>=thr; near=p>=thr+cd*.00187
        if fire: E,yw,pt=view(); V=[round(e.rf(0x80382CA0+4*j),2) for j in range(3)]; e.step('R B' if cd>=0 else 'R B' ,0,0); break
        if near and cd<0: e.step('R C_Right')
        else: aim('R')
    p1=p; k=0
    for i in range(126):
        e.step('C_Right' if i%4<2 else '')
        if i in(40,100):
            o=e.w(0x8004A9E8+16); wp=pos(e)[1]
            if o>>24==0x80: q=[round(a+b) for a,b in zip(pg.pos(e,e.w(o+0x48))[0],wp)]; print('  ',i,q,end='')
    for i in range(6): e.step()
    o=e.w(0x8004A9E8+16); wp=pos(e)[1]
    if o>>24==0x80: q=[round(a+b) for a,b in zip(pg.pos(e,e.w(o+0x48))[0],wp)]
    print('\n',thr,cd,'at',round(p1,4),[round(v) for v in E],round(yw,3),round(pt,3),V,'land',q,'range',round(np.hypot(q[0]-E[0],q[2]-E[2])) if q else None,hex((ground(q[0],q[2]) or (0,0))[1]),'end',round(sum(prog(e)[:2]),4),P2(),round(time.time()-t0),flush=True)
e.close()
