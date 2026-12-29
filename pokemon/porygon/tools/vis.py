import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *
import math
P0=sv[0xc8e0:0xc8e0+0x3a0]; W4=(2000.,0.,2500.)
def pk(p,i,a,t,x,y,z,yaw,pose): return p[:0x20+24*i]+struct.pack('>I5f',(137<<19)|(a<<13)|pose,t,x-W4[0],y,z-W4[2],yaw)+p[0x38+24*i:]
def photo(E,yaw,pit,L,items=False):
    p=P0; e=(E[0]-W4[0],E[1],E[2]-W4[2])
    p=setf(p,8,*e,e[0]+20*math.cos(pit)*math.sin(yaw),e[1]+20*math.sin(pit),e[2]+20*math.cos(pit)*math.cos(yaw))
    for i in range(12): p=p[:0x20+24*i]+b'\xff'*4+p[0x24+24*i:]
    for i,l in enumerate(L): p=pk(p,i,*l)
    return p
P2=(7,30.,3737.18,103.12,3819.06,3.32,0)
if __name__=='__main__':
    # visibility of hidden P2 from places along the cart line, main = eating Porygon placed in front so the photo scores
    Q=[];K=[]
    for f in('cp0','cp0.5','cp1'):
        for m,c,E in pickle.load(open('/tmp/w/%s.p'%f,'rb'))[::6]:
            if m<3.7: continue
            b=math.atan2(P2[2]-E[0],P2[4]-E[2]); d=math.hypot(P2[2]-E[0],P2[4]-E[2])
            Q.append(photo(E,b,math.atan2(103-E[1],d),[P2])); K.append((f,round(m,3),[round(x) for x in E],round(math.degrees(b),1),round(d)))
    for k,r in zip(K,prun(Q)): print(k,'px',r['px'][0],'clr',r['clr'][0],'tot',r['tot'][0])
