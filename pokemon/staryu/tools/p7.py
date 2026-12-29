from bot import *
import bot
# tag g x K mstop : idle g, dash to x in block 3, side view K steps, then face back; block 4 dash to mstop, zoom, shoot (TMIN env)
tag,g,x,K,mt=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
e=Biz('p7'+tag,secs=110); e.step(); e.load('/srv/bz/w/R_b3.State'); e.step(); LG=[]
for i in range(g): e.step()
k=-1
while True:
    bl=e.w(e.w(0x80366BAC)); m=e.rf(0x80366BA4)
    if bl==4 and m>=mt: break
    if bl==3 and m>x: k+=1; e.step('C_Left' if k in (0,17+K) else '')
    else: e.step('R')
r=shoot(e,3,tmax=120,wait=12,log=LG,extra='R'); print(tag,'shoot',r)
if r:
    for i in range(3): e.step('Z')
    c=st(e); q=star(e,3); print(tag,'after',e.n,'T',c['T'],'m%.4f lat%.3f'%(c['blk']+c['p'],c['lat']),round(math.hypot(q['x']-c['eye'][0],q['z']-c['eye'][2])),round(q['x']),round(q['z']),'phi%.2f'%e.rf(0x802D2828),flush=True)
    e.save('/srv/bz/w/P3%s.State'%tag); pickle.dump(dict(m=c['blk']+c['p'],lat=c['lat'],s=(q['x'],q['z']),phi=e.rf(0x802D2828),T=c['T'],log=e.log),open('P3%s.p'%tag,'wb'))
e.close()
