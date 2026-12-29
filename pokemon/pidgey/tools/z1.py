# how soon after Z can a photo be taken; and apple flight, by thrown pitch
from pg import *
mode=sys.argv[1]; e=Biz('z'+mode,secs=55); e.load('/srv/bz/w/S2_1440.State'); e.c={}; n=1440
def ph(): return e.rd(PH,20*0x3a0)
if mode[0]=='z':
    k=int(mode[1:]); b0=ph()
    for i in range(1,45):
        b='Z' if i>5 else ''
        if i>=5+k and i<8+k: b='Z A'
        e.step(b); c=ph()
        if c!=b0:
            for j in range(20):
                r=c[j*0x3a0:(j+1)*0x3a0]
                if r!=b0[j*0x3a0:(j+1)*0x3a0]: print(k,'photo at',i-5,'after Z; cam',[round(x,2) for x in struct.unpack('>6f',r[8:0x20])],'now',round(cam(e)[0][2],2))
            break
    else: print(k,'none; items',e.w(0x8004A9E8+16)>>24)
else:
    d=int(mode[1:]); 
    for i in range(d): e.step('',0,int(sys.argv[2]))
    print(d,'view',view(e),'cur',[round(e.rf(0x80382C1C+4*i),1) for i in range(3)],cam(e)[0]); r=[]
    for i in range(110):
        e.step('A' if i<3 else '',0,0); o=e.w(0x8004A9E8+16)
        if o>>24==0x80 and i%2==0:
            do=e.w(o+0x48); r.append((i,[round(x) for x in pos(e,do)[0]]))
    print(d,r[:12:2],r[12::8])
e.close()
