from bot import *
e=Biz('p2t',secs=60); e.step(); e.load('/srv/bz/w/P2.15.State'); L=[]; e.step('Z'); 
for i in range(260):
    e.step('Z' if i%60<40 else 'Z R'); c=st(e); q=star(e,3); L.append((c['T'],c['m'] if 'm' in c else c['blk']+c['p'],c['lat'],c['yaw'],q['yaw'],q['at'],q['anim'],[q[k] for k in 'xyz'],c['eye'],e.rf(0x802D2828),[(p['beh'],p['pf'],p['yaw']) for p in pokes(e,(120,))]))
pickle.dump(L,open('p2t.p','wb')); e.close()
p=None
for l in L[:70:3]+L[70::12]: print(l[0],round(l[1],4),'lat%.3f cy%.2f'%(l[2],l[3]),'yaw%.3f'%l[4],round(l[5],1),hex(l[6]),'d%.0f h%.0f'%(math.hypot(l[7][0]-l[8][0],l[7][2]-l[8][2]),l[7][1]-l[8][1]),'phi%.2f'%l[9],l[10])
