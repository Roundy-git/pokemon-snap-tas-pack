from bot import *
# args: tag, m (block 4 part) to start turning, side steps, extra wait steps
tag,mt,side,ex=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
e=Biz('p3'+tag,secs=100); e.step(); e.load('/srv/bz/w/R_b3.State'); e.step(); LG=[]
def pr(t):
    c=st(e); q=star(e,3); print(tag,t,e.n,'T',c['T'],'m%.4f lat%.3f'%(c['blk']+c['p'],c['lat']),q and (round(math.hypot(q['x']-c['eye'][0],q['z']-c['eye'][2])),hex(q['st']),round(q['x']),round(q['z'])),'phi%.2f'%e.rf(0x802D2828),flush=True); return c
for i in range(int(sys.argv[5])): e.step()
while True:
    e.step('' if (e.w(0x80366BAC) and e.w(e.w(0x80366BAC))==3 and e.rf(0x80366BA4)>float(sys.argv[6])) else 'R'); m=e.rf(0x80366BA4); b=e.w(e.w(0x80366BAC))
    if b==4 and m>=mt: break
e.step('C_Left')
for i in range(17): e.step()
for i in range(side): e.step()
e.step('C_Left')
for i in range(17): e.step()
for i in range(ex): e.step('Z')
r=shoot(e,3,tmax=90,wait=12,log=LG); print(tag,'shoot',r)
if r:
    for i in range(3): e.step('Z')
    pr('after'); e.save('/srv/bz/w/P3%s.State'%tag); c=st(e); q=star(e,3)
    pickle.dump(dict(m=c['blk']+c['p'],lat=c['lat'],s=(q['x'],q['z']),phi=e.rf(0x802D2828),T=c['T'],log=e.log),open('P3%s.p'%tag,'wb'))
e.close()
