import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *
P=[sv[a:a+0x3a0] for a in (0x6aa0,0x54e0,0x8400)]
def show(p):
    print(struct.unpack('>I',p[:4]),struct.unpack('>6f',p[8:32]))
    for i in range(12):
        w,=struct.unpack('>I',p[0x20+24*i:0x24+24*i])
        if w>>19!=8191: print('  ',i,w>>19,'anim',(w>>13)&63,'special',(w>>8)&31,'pose',w&255,[round(v,2) for v in struct.unpack('>5f',p[0x24+24*i:0x38+24*i])])
if __name__=='__main__':
    for p in P: show(p)
    for r in prun(P,n=1): print(r)
