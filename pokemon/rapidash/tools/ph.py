import sys; sys.path.insert(0,'/tmp/w/emu')
from drv import *
from oracle import prun,setf; import struct
PH1=open('/tmp/r/ph1.bin','rb').read(); BO=np.array([2000.,0,1500]); AN={0x2da0:0,0x18f0:1,0x22e0:2,0x53e0:3,0x6930:4,0x3810:5}
def snap(d): return dict(k=d.k,p=d.c['blk']+d.c['p'],E=d.E.copy(),P=[(q['o']&0xfffff,AN.get(q['anim']&0xffff,0),q['at'],q['x'],q['y'],q['z'],q['yaw']) for q in d.P if math.hypot(q['x']-d.E[0],q['z']-d.E[2])<5000])
def rec(s,yaw,pit,main):
    E=s['E']-BO; A=E+20*np.array([math.sin(yaw)*math.cos(pit),math.sin(pit),math.cos(yaw)*math.cos(pit)]); p=setf(PH1,8,*E,*A); L=sorted(s['P'],key=lambda q:q[0]!=main)
    for k in range(12):
        m=struct.pack('>I5f',(78<<19)|(L[k][1]<<13)|(5 if L[k][1]==5 else 0),L[k][2],L[k][3]-BO[0],L[k][4],L[k][5]-BO[2],L[k][6]) if k<len(L) else struct.pack('>I5f',0xfff80000,0,0,0,0,0); p=p[:0x20+24*k]+m+p[0x38+24*k:]
    return p
def best(s,main=0xba30,y0=-3.04,p0=.13,w=.12,n=5,rounds=3):
    b=None
    for r in range(rounds):
        J=[(y0+w*(i/(n-1)*2-1),p0+w*.7*(j/(n-1)*2-1)) for i in range(n) for j in range(n)]
        for (y,p),o in zip(J,prun([rec(s,y,p,main) for y,p in J],n=1)):
            if b is None or o['score']>b[0]: b=(o['score'],y,p,o['same'],o['clr'][:5],o['tot'][:5])
        y0,p0=b[1],b[2]; w*=.35
    return b
