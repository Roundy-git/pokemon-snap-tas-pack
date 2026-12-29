from p5 import *
c=C3('amb2',{}); c.pair=True; c.load(pickle.load(open('u2.p','rb')))
def allp(e):
    o=e.w(0x80200000) if 0 else None
    return {q['o']:q for q in pokes(e,tuple(range(1,160)))}
A=allp(c.e); print([(hex(o),q['id'],q['beh'],q['fl'],hex(q['anim']),round(q['x']),round(q['y']),round(q['z']),q['at']) for o,q in A.items()])
for i in range(45):
    t0=c.T(); b={1:'C_Left',2:'C_Left',0:'C_Right',3:'C_Left'}[c.e.w(0x80382BFC)]; k=0
    while c.T()<t0+17 and k<30:
        s=c.e.w(SEED); c.step(b if c.T()-t0<2 else '',raw=True); k+=1; d=draws(s,c.e.w(SEED)); B=allp(c.e); ch=[]
        for o,q in B.items():
            a=A.get(o)
            if a is None: ch.append((q['id'],q['beh'],'new')); continue
            if q['anim']!=a['anim'] or q['at']<a['at']-1: ch.append((q['id'],q['beh'],hex(a['anim'])[-5:],'%.1f'%a['at'],hex(q['anim'])[-5:],q['fl']))
        A=B
        if d or ch: print(c.T(),d,ch)
c.e.close()
