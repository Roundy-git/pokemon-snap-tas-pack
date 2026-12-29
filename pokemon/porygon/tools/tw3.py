from lib import *; import pg,time
# args tag thr yaw pitch n
tag=sys.argv[1]; thr,ty,tp=map(float,sys.argv[2:5]); t0=time.time()
e=Biz('tw'+tag); e.step(); e.load('/srv/bz/w/rivb_3.8.st'); fw(e,0x80366BA8,0.)
def view():
    idx,wp,E,A=pos(e); d=[a-b for a,b in zip(A,E)]; n=sum(q*q for q in d)**.5; return E,np.arctan2(d[0],d[2]),np.arcsin(d[1]/n)
w0=0; best=None; py=pp=0
for i in range(420):
    E,yw,pt=view(); idx,p,c=prog(e)
    if not w0:
        ey=(ty-yw+np.pi)%(2*np.pi)-np.pi; ep=tp-pt; x=int(np.clip(-ey*700,-80,80)); y=int(np.clip(ep*400,-70,70)) if i>5 else 0
        if abs(x)<8 and x: x=int(np.sign(x)*8)
        b='R'
        if idx+p>=thr: b='R B'; w0=i; print('throw',i,idx+p,[round(q) for q in E],round(yw,3),round(pt,3),[round(e.rf(0x80382CA0+4*k),2) for k in range(3)])
        e.step(b,x,y)
    else:
        k=(i-w0-1)%4; e.step('C_Right' if k<2 and i>w0 else '')
    if w0:
        o=e.w(0x8004A9E8+16); q=None
        while o>>24==0x80:
            if e.w(o)==309 or 1: q=[a+b for a,b in zip(pg.pos(e,e.w(o+0x48))[0],pos(e)[1])]; break
            o=e.w(o+4)
        P2=[r for r in pg.pokes(e,[137])]
        if (i-w0) in(1,30,80,110,125,140) or q is None and best: print(i-w0,round(prog(e)[0]+prog(e)[1],4),q and [round(v) for v in q],[(hex(r['anim']),r['beh'],[round(v) for v in r['P']],hex(r['flags'])) for r in P2],flush=True)
        if q is None and best: print('last',best); break
        if q: best=[round(v) for v in q]
    if time.time()-t0>100: break
if w0:
    for j in range(60): e.step()
    print('after',prog(e),[(hex(r['anim']),r['beh'],[round(v) for v in r['P']]) for r in pg.pokes(e,[137])])
e.shot('/tmp/w/tw%s.png'%tag); e.close()
