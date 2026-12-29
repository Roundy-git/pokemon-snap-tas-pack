from p5 import *
import sys
c=C3('dit2'+sys.argv[1],{}); c.pair=True; c.load(pickle.load(open(sys.argv[1]+'.p','rb'))); e=c.e
def D(): return {q['o']:q for q in pokes(e,(1,))}
A=D(); S={o:(c.T(),q) for o,q in A.items()}; t=time.time(); out=[]
while time.time()-t<48:
    t0=c.T(); b={1:'C_Left',2:'C_Left',0:'C_Right',3:'C_Left'}[e.w(0x80382BFC)]; k=0
    while c.T()<t0+17 and k<30:
        s=e.w(SEED); c.step(b if c.T()-t0<2 else '',raw=True); k+=1; d=draws(s,e.w(SEED)); B=D(); T=c.T()
        for o,q in B.items():
            a=A[o]
            if q['anim']!=a['anim'] or (q['at']<a['at']-1): 
                out.append((hex(o)[-5:],T-S[o][0],hex(a['anim'])[-5:],'%.1f'%a['at'],'->',hex(q['anim'])[-5:],'d%d'%d,T,'(%.0f,%.0f,%.2f)'%(q['x'],q['z'],q['yaw']),'lp',a['lp'],q['lp'])); S[o]=(T,q)
        A=B
for l in sorted(out,key=lambda l:(l[0],l[7])): print(*l)
e.close()
