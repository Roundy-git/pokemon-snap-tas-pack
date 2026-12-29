import struct
u=open('/root/w/snap.z64','rb').read(); j=open('/root/w/jp.z64','rb').read()
def mask(b):
    o=[]
    for (w,) in struct.iter_unpack('>I',b):
        op=w>>26
        o.append(op<<26 if op in(2,3) else (w&0xffff0000 if op not in(0,16,17) else w))
    return o
J=mask(j[:0xB00000])
import array
idx={}
for i in range(0,len(J)-4): idx.setdefault((J[i],J[i+1],J[i+2],J[i+3]),[]).append(i)
def cmp(n,s,e):
    U=mask(u[s:e]); best=None
    from collections import Counter
    c=Counter()
    for k in range(0,len(U)-4):
        for h in idx.get(tuple(U[k:k+4]),[])[:50]: c[h-k]+=1
    print(n,'words',len(U),'aligned blocks (jp offset,matches):',[(hex(4*o),m) for o,m in c.most_common(4)])
cmp('cave grimer/muk code',0x642CC0,0x6438F0)
cmp('cave main',0x6401B0,0x640900)
cmp('pokemon.c',0x4FE780,0x503C10)
cmp('503C10',0x503C10,0x504770)
cmp('player.c',0x4F0400,0x4F4000)
cmp('ground',0x61E00,0x62600); cmp('block',0x5F0A0,0x60860)
