import io,contextlib
from geo import *
import sqm
P0='/mnt/project-files/snap-tools/squirtle/'
ns={}
s=open(P0+'o.py').read().split("for a in (0x40dfe4")[0].split('\n',1)[1]
s=s.replace("exec(open('/tmp/m.py').read().split(\"if __name\")[0])","")
s="\n".join(l for l in s.split('\n') if not l.startswith(('exec','print','s=','ws=','for q','    p=w(ws','    if p>0')))
exec(s)
def lanes():
    gf=w(0x40e7dc)-W
    A=[rd(0x3fa4f8),rd(0x3fa6a0)]; B=[rd(0x3fc724),rd(0x3fc9bc)]
    return A,B
A,B=lanes()
def cart(t,cp): # t in 0..2 ; returns units*100 global
    s,o=(A,0) if t<1 else (B,4000); t=t if t<1 else t-1
    q=[bs(P,n,min(t,.999)) for n,P in s]
    p=[q[0][j]*(1-cp)+q[1][j]*cp for j in range(3)]; return p[0],p[1],p[2]+o
if __name__=='__main__':
    # check vs log
    for f,x,y,z in C[60::120]:
        b=min((math.hypot(cart(t/200,.5)[0]-x,cart(t/200,.5)[2]-z),t/200) for t in range(300)); print(f,round(x),round(z),'rail err',round(b[0]),b[1])
    for o,t in T.items():
        H=[]
        for f,p in list(t.items())[::6]:
            for k in range(0,300,6):
                for cp in(0,.25,.5,.75,1):
                    c=cart(k/200,cp); d=math.hypot(p[0]-c[0],p[2]-c[2])
                    if not 210<d<1700: continue
                    l=launch(*p,math.atan2(p[0]-c[0],p[2]-c[2]))
                    if region(l)and region(l)[-1]=='L': H.append((f-min(t),k/200,cp,round(d),region(l),round(l[0]),round(l[2])))
        print(o,len(H),{c:sum(h[2]==c for h in H) for c in(0,.25,.5,.75,1)}); 
        if o=='ba58': print(*sorted(H)[::max(1,len(H)//25)],sep='\n')
