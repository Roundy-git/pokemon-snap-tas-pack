from gb import *
def full(e):
    r=[]
    for q in objs(e):
        ud=e.w(q['o']+0x58)
        if ud>>24==0x80: q.update(an=e.w(ud+0x80),sp=e.w(ud+0x10C)&0xffff,sp2=e.w(ud+0x10C)>>16,beh=e.w(ud+0x10),path=e.rf(ud+0xEC),rad=e.rf(ud+0x58),ud=ud,pp=e.w(ud+0xE8))
        r.append(q)
    return r
def pk(e): return [q for q in full(e) if q['id']==25]
def d(q): return (hex(q['o'])[-5:],[round(v,1) for v in q['p']] if q['p'] else None,q['yaw'] and round(q['yaw'],3),round(q['t'],2),'fl%x'%q['fl'],hex(q['an'])[-6:],q['sp'],q['sp2'],q['beh'],round(q['path'],3))
