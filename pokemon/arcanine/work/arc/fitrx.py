# fit the crosshair column rx of a state: push the stick sideways in the game and see when the view starts to turn. Writes the state's .p and world
import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *
g=G('fr'+sys.argv[1],90)
for n in sys.argv[1:]:
    R={}
    g.load(n); z0=cpy(g.z); 
    for sx in ((40,-40) if abs(z0.rx)<50 else (-40,) if z0.rx>0 else (40,)):
        g.load(n); rec=[]
        for f in range(75):
            m=g.step('',sx,0); c=g.cart(); 
            rec.append((c['blk']+c['m'],[c['at'][k]-c['eye'][k] for k in range(3)]))
        for rx in range(-60,61):
            z=cpy(z0); z.rx=rx; S=[]
            for f in range(76): S.append((z.blk+z.m,[z.at[k]-z.eye[k] for k in range(3)])); co.step(z,0,sx,0)
            e=[min(1000*abs(m-a)+sum(abs(v[k]-b[k]) for k in range(3)) for a,b in S) for m,v in rec]
            R.setdefault(rx,0); R[rx]+=float(np.median(e[-40:]))
    o=sorted(R,key=R.get); print(n,'sim rx',z0.rx,'err %.3f'%R[z0.rx],'best',[(k,round(R[k],3)) for k in o[:5]],flush=True)
g.e.close()
