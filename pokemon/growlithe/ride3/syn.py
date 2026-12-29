# syn.py : make a photo record from the simulator's world, so the game's own scorer can judge it
from feed import *; from aim import *; from score import prun
import struct
T0=pickle.load(open('PH_m6.p','rb'))[0][0]; HD={m['anim']:0 for m in mons_of(T0)}
WD={}
for i in range(12):
    w_=struct.unpack('>I',T0[0x20+24*i:0x24+24*i])[0]
    if (w_>>19)==58: WD[(w_>>13)&63]=w_&0x1fff
def rec(z,e,at):
    e,at=list(e),list(at); b=bytearray(T0); b[8:32]=struct.pack('>6f',*e,*at); i=0
    for i,v in enumerate(sorted(z.v,key=lambda v:(abs((math.atan2(v.x-e[0],v.z-e[2])-math.atan2(at[0]-e[0],at[2]-e[2])+math.pi)%(2*math.pi)-math.pi)))): b[0x20+24*i:0x38+24*i]=struct.pack('>I5f',(58<<19)|(v.an<<13)|WD.get(v.an,0),v.at,v.x,v.y,v.z,v.yaw)
    return bytes(b)
if __name__=='__main__':
    print(WD,[(hex(struct.unpack('>I',T0[0x20+24*i:0x24+24*i])[0]>>19),) for i in range(5)])
    X=pickle.load(open('PH_m6.p','rb')); w=wb(open('st/w_m5f.wb','rb').read()); w.nrand=0; r=pickle.load(open('rest_m5.p','rb')); L,_=steps(w,*r[1:4]); t6=wb(open('st/w_m6.wb','rb').read()).c.t
    while w.c.t<t6: wstep(w,*L.pop(0))
    Z=[]; z=cpw(w)
    for t in range(60): p=cpw(z); wstep(z,0,0,0); f=cpw(z); VL.photo(C.byref(f),C.byref(p)); Z.append(f)
    R=[]
    for x in X:
        e,at,*_=view_of(x[0]); G_=mons_of(x[0]); z=min(Z,key=lambda z:sum(min([abs(v.at-m['time']) for v in z.v if v.an==m['anim']]+[9]) for m in G_)); R.append(rec(z,map(float,e),map(float,at)))
    t=time.time(); Q=prun([x[0] for x in X]+R,n=3); n=len(X); d=[b['score']-a['score'] for a,b in zip(Q[:n],Q[n:])]; print('simulated positions in the game scorer minus real photos:',d,round(time.time()-t))
    a,b=X[0][0],R[0]
    for i in range(3): print([struct.unpack('>I5f',q[0x20+24*i:0x38+24*i]) for q in (a,b)])
    print(a[0x20+72:0x20+96].hex(),[ (hex(i),a[i],b[i]) for i in range(0x68,0x3a0) if a[i]!=b[i]][:8],Q[0],Q[n])
