import sys
src=open('/tmp/w/tw4.py').read().split('def P2()')[0]
src=src.replace("e.load('/srv/bz/w/rivb_3.8.st'); fw(e,0x80366BA8,0.)","e.load('/srv/bz/w/tw_%s.st'%sys.argv[4])").split('for i in range(330)')[0]
exec(src)
for thr in map(float,sys.argv[5:]):
    e.load('/srv/bz/w/tw_%s.st'%sys.argv[4])
    for i in range(40):
        if sum(prog(e)[:2])>=thr: print('fire',sum(prog(e)[:2])); e.step('R B'); break
        aim('R')
    for i in range(330):
        e.step('C_Right' if i%4<2 else '')
        if i in(118,122,128) or i%60==0 and i>120:
            o=e.w(0x8004A9E8+16); wp=pos(e)[1]; q=[round(a+b,1) for a,b in zip(pg.pos(e,e.w(o+0x48))[0],wp)] if o>>24==0x80 else None
            r=[r for r in pg.pokes(e,[137]) if r['beh']==2]; print(i,round(sum(prog(e)[:2]),4),q,[(hex(v['anim']),[round(a+b) for a,b in zip(v['P'],wp)],hex(v['pf'])) for v in r],flush=True)
    e.save("/srv/bz/w/wake.st"); pickle.dump(e.log,open("/tmp/w/wake.log","wb")); e.shot('/tmp/w/t5%s.png'%tag); print(time.time()-t0,flush=True)
e.close()
