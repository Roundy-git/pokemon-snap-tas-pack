from bot import *
R=sys.argv[1]=='R'; e=Biz('t3'+sys.argv[1],secs=100); e.step(); e.load('/srv/bz/w/R_b3.State'); e.step(); t0=time.time(); L=[]
print(shoot(e,3,log=L),flush=True)
for i in range(60): e.step()
e.save('/srv/bz/w/S3orb.State'); seen=0
while time.time()-t0<75:
    if R and e.w(0x80040CF4)>5000: e.step('R')
    else: e.step()
    c=st(e); P=pokes(e,(120,)); L.append((c,P,e.rf(0x802D2828)))
    if c['blk']>=5 and c['p']>.45: break
pickle.dump((L,e.log),open('t3%s.p'%sys.argv[1],'wb')); 
for c,P,o in L[::25]:
    q=[q for q in P if q['beh']==3]
    if q: q=q[0]; dx,dz=q['x']-c['eye'][0],q['z']-c['eye'][2]; print(c['T'],c['blk'],round(c['p'],3),'H%.1f'%math.hypot(dx,dz),'dy%.0f'%(q['y']-c['eye'][1]),'az-o %.3f'%wr(math.atan2(dx,dz)-o),hex(q['st']))
e.close()
