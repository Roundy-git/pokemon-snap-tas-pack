from bot import *
e=Biz('p1'+sys.argv[1],secs=100); e.step(); e.load('/srv/bz/w/R_b3.State'); e.step(); LG=[]
def pr(tag):
    c=st(e); q=star(e,3); print(tag,e.n,'T',c['T'],'m%.4f lat%.3f yaw%.2f pit%.2f'%(c['blk']+c['p'],c['lat'],c['yaw'],c['pit']),q and (round(math.hypot(q['x']-c['eye'][0],q['z']-c['eye'][2])),hex(q['st']),hex(q['pf']),round(q['yaw'],3)),flush=True); return c
while True:
    e.step('R'); m=e.rf(0x80366BA4); b=e.w(e.w(0x80366BAC))
    if b==4 and m>=float(sys.argv[1]): break
pr('dash')
e.step('C_Right'); 
for i in range(17): e.step()
pr('t1'); e.step('C_Right')
for i in range(17): e.step()
pr('t2')
while True:
    c=st(e); q=star(e,3)
    if not q: print('gone'); break
    d=math.hypot(q['x']-c['eye'][0],q['z']-c['eye'][2])
    break
    e.step('R')
e.save('/srv/bz/w/P1%s.State'%sys.argv[1]+''); pr('ready')
r=shoot(e,3,tmax=110,wait=14,log=LG); print('shoot',r); pr('after')
if r:
    for i in range(12): e.step('Z')
    pr('a12'); e.save('/srv/bz/w/P2%s.State'%sys.argv[1]+'')
pickle.dump((LG,e.log),open('p1.p','wb')); e.close()
for c,P,o in LG[::6]:
    q=[q for q in P if q['beh']==3]; print(c['T'],round(c['blk']+c['p'],3),round(c['yaw'],2),round(c['pit'],2),q and [round(x,2) for x in ang(c,mid(q[0]))]+[round(q[0]['yaw'],2)])
