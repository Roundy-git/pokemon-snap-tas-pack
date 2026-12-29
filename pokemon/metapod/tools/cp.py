import sys; sys.argv=['x','1','1']
import jo; from jo import *
import struct
sys.path.insert(0,'/srv/bz/score'); from score import prun
from lib import record
V=[]
for n in ('Y0','Y1'):
    log,r=pickle.load(open(n+'.r','rb')); Q=replay(log); B=r[3][1][1]; f=struct.unpack('>8f',B[:32]); q=r[3][2]
    print(n,'GAME photo',q['score'],q['same'],q['clr'][:5],q['tot'][:5],hex(struct.unpack('>I',B[:4])[0]),hex(struct.unpack('>I',B[4:8])[0]))
    d=det(Q); print('sim',d.total,d.same,list(d.clr)[:4],list(d.tot)[:4])
    # items in the photo
    print([(hex(z[0]),[round(v,1) for v in z[1:]]) for z in [struct.unpack('>I3f',B[0x140+16*i:0x150+16*i]) for i in range(8)] if z[0]>>16!=0xff00])
    # own record of the same place
    e=np.array(f[2:5],np.float32); a=np.array(f[5:8],np.float32); P_=[]
    for i in range(12):
        w,at,x,y,z,yaw=struct.unpack('>I5f',B[0x20+24*i:0x38+24*i])
        if w>>19==11: P_.append(dict(id=11,anim=(1 if (w>>8)&0xff==0x20 else 0),time=at,pos=(x,y,z),yaw=yaw))
    print('view',f[2:],Q.z.eye[:],Q.z.at[:]); V.append(record(3,3,e,a,P_))
for q in prun(V,n=1): print('game scorer without the rest',q['score'],q['same'],q['clr'][:5],q['tot'][:5])
