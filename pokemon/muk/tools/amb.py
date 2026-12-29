from p5 import *
c=C3('amb',{}); c.pair=True; c.load(pickle.load(open('u2.p','rb'))); p=P4(c); L=[]; s=c.e.w(SEED); T=c.T(); ev=len(c.ev); nd={}
ids=lambda: {q['o']:(q['id'],q['beh'],q['anim'],q['x'],q['y'],q['z']) for q in pokes(c.e,(41,88,89,1,132,124,37))}
for i in range(45):
    t0=c.T(); b={1:'C_Left',2:'C_Left',0:'C_Right',3:'C_Left'}[c.e.w(0x80382BFC)]; k=0
    while c.T()<t0+17 and k<30:
        T=c.T(); s=c.e.w(SEED); n=len(c.ev); c.step(b if c.T()-t0<2 else '',raw=True); k+=1; d=draws(s,c.e.w(SEED))
        if d: L.append((c.T(),d,[(b_,'iwXh'[k_],t) for t,b_,k_ in c.ev[n:]]))
print(c.T()); 
for l in L: print(l)
print({v[:3] for v in ids().values()})
c.e.close()
