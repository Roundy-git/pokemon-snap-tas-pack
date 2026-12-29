import sys; sys.path.insert(0,'/tmp/w/emu')
from rsc import *; from oracle import prun,setf; import struct
PH=open('/tmp/r/ph4.bin','rb').read(); PH5=open('/tmp/r/ph5.bin','rb').read()
FL={5:103,6:104,7:105,8:106}
def rec(q,a=0,E=None,blk=4):
    E=eye(q) if E is None else E; o=O4 if blk==4 else O5; yaw,pit=q[3],q[4]; E=E-o
    A=E+20*np.array([math.sin(yaw)*math.cos(pit),math.sin(pit),math.cos(yaw)*math.cos(pit)])
    p=setf(PH if blk==4 else PH5,8,*E,*A); ms=[]
    for i in range(NM):
        if q[8+4*i]<0: continue
        P=pos(q,i); an,t=KEY[int(q[8+4*i])]; ms.append(struct.pack('>I5f',(4<<19)|(an<<13)|FL.get(an,0),t,*(P[:3]-o),P[3]))
    for k in range(12): p=p[:0x20+24*k]+(ms[k] if k<len(ms) else struct.pack('>I5f',0xfff80000,0,0,0,0,0))+p[0x38+24*k:]
    return p
if __name__=='__main__':
    R=[]
    for f in sys.argv[1:]: R+=pickle.load(open(f,'rb'))
    R.sort(key=lambda r:-r[1]); S=R[:24]; O=prun([rec(r[2]) for r in S],n=4)
    for r,o in zip(S,O): print('p%.3f'%PR[int(r[2][0])],'model %d real %d same %d'%(r[1],o['score'],o['same']),o['clr'][:6],o['tot'][:6],[int(x[3]) for x in score(0,r[2])[2]])
