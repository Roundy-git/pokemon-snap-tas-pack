import sys; sys.path.insert(0,'/tmp/w/emu')
from rs2 import *; from oracle import prun,setf; import struct
PH=[open('/tmp/r/ph%d.bin'%i,'rb').read() for i in (0,1)]; BO=[(0,0,0),(2000,0,1500)]
def rec(q,a):
    E=eye(q); blk=int(PR[int(q[0])]>=1); o=np.array(BO[blk],float); yaw,pit=q[3],q[4]; E=E-o
    A=E+20*np.array([math.sin(yaw)*math.cos(pit),math.sin(pit),math.cos(yaw)*math.cos(pit)])
    p=setf(PH[blk],8,*E,*A); ms=[]
    for i in [a]+[j for j in range(5) if j!=a]:
        if q[8+4*i]<0: continue
        P=pos(q,i); an,t=KEY[int(q[8+4*i])]; ms.append(struct.pack('>I5f',(78<<19)|(an<<13)|(5 if an==5 else 0),t,*(P[:3]-o),P[3]))
    for k in range(12): p=p[:0x20+24*k]+(ms[k] if k<len(ms) else struct.pack('>I5f',0xfff80000,0,0,0,0,0))+p[0x38+24*k:]
    return p
if __name__=='__main__':
    R=[]
    for f in sys.argv[1:]: R+=pickle.load(open(f,'rb'))
    R.sort(key=lambda r:-r[0]); S=[]
    for u in sorted({r[3] for r in R}): S+=[r for r in R if r[3]==u][:8]
    O=prun([rec(r[4],r[2]) for r in S],n=4)
    for r,o in zip(S,O): print(bin(r[3]),r[2],'model %d real %d same %d'%(r[1],o['score'],o['same']),'clr',o['clr'][:5],'tot',o['tot'][:5],'model',[int(score(r[2],r[4])[2][i][3]) for i in [r[2]]+[j for j in range(5) if j!=r[2]]])
