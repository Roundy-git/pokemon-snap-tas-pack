import struct,difflib,json
us=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read(); jp=open('/root/w/jp.z64','rb').read()
from importlib.machinery import SourceFileLoader
src=open('/root/w/t/j2.py').read().split('import sys\nJ={}')[0]; exec(src)
def pairs(r,i0,n):
    """instr index -> absolute address from lui+lo"""
    W=ins(r,i0,i0+4*n); hi={}; out={}
    for k,w in enumerate(W):
        op=w>>26; rs=(w>>21)&31; rt=(w>>16)&31; im=w&0xffff; s=im-65536 if im>32767 else im
        if op==15: hi[rt]=im<<16; continue
        if op in(9,35,43,49,57,33,37,41,32,36,40,53,61) and rs in hi: out[k]=(hi[rs]+s)&0xffffffff
    return out
SEG=((0x47380,0x4B670,0x46e50),(0x825E30,0x82A280,0x833df0),(0x4F0610,0x4F8B20,0x4efcf0))
want=[0x8034AB94,0x8034AB98,0x8034AE48,0x8034AE4C,0x8034AF38,0x8034AF2C,0x80382C30,0x80382C00,0x80382C14,0x80382C1C,0x80382C20,0x80382C24,0x800AC0E0,0x800B0598]
from collections import Counter
M={w:Counter() for w in want}
for a,b,g in SEG:
    n=(b-a)//4; U=[msk(w) for w in ins(us,a,b)]; V=[msk(w) for w in ins(jp,g,g+4*n+0x400)]
    pu=pairs(us,a,n); pj=pairs(jp,g,n+256)
    for m in difflib.SequenceMatcher(None,U,V,autojunk=False).get_matching_blocks():
        for k in range(m.size):
            x=pu.get(m.a+k); y=pj.get(m.b+k)
            if x in M and y: M[x][y]+=1
for w in want: print(hex(w),[(hex(k),c) for k,c in M[w].most_common(2)])
