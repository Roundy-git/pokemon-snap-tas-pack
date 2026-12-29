"""dump everything needed to plan from a savestate: cart sim state, stars with spin rates, phase"""
from live import *
def dump(tag,out):
    e=Biz('sn'+tag,secs=40); e.step(); e.load('/srv/bz/w/%s.State'%tag); 
    for i in range(3): e.step('Z')
    a={q['beh']:q for q in pokes(e,(120,))}; sm=e.rf(M+0x28); assert abs(sm-.000375)<2e-5,sm
    c=getC(e); q=st(e); by=ct.string_at(ct.byref(c),ct.sizeof(c)); s=dict(c=by,lat=e.rf(M+4),sm=sm,phi=e.rf(0x802D2828),T=q['T'],stars=a,yaw=q['yaw'],pit=q['pit'],eye=q['eye'],ry=e.rf(M+0x1c))
    e.step('Z'); b={q['beh']:q for q in pokes(e,(120,))}; e.step('Z R'); e.step('Z R'); e.step('Z'); s['sR']=e.rf(M+0x28)
    s['rate']={k:wr(b[k]['yaw']-a[k]['yaw']) for k in a}; s['dat']={k:b[k]['at']-a[k]['at'] for k in a}; pickle.dump(s,open(out,'wb')); e.close()
    print(tag,c.blk+c.m,s['sm'],s['sR'],s['phi'],s['T'],[(k,round(math.hypot(q_['x']-q['eye'][0],q_['z']-q['eye'][2])),round(q_['yaw'],2),round(s['rate'][k],4),round(q_['at'],1),s['dat'][k],hex(q_['anim']),hex(q_['st']),hex(q_['pf'])) for k,q_ in a.items()])
if __name__=='__main__': dump(sys.argv[1],'D_%s.p'%sys.argv[1])
