import struct,difflib
exec(open('/root/w/cmp.py').read().split('import array')[0])
d=bytearray(j)
for a in(0x469d0,0x469dc):
    w=struct.unpack('>I',d[a:a+4])[0]; assert w&0xffff==8; d[a:a+4]=struct.pack('>I',w-4)
def crc(d,seed):
    M=0xffffffff; t1=t2=t3=t4=t5=t6=seed
    for i in range(0x1000,0x101000,4):
        v=struct.unpack('>I',d[i:i+4])[0]
        if (t6+v)&M<t6: t4=(t4+1)&M
        t6=(t6+v)&M; t3^=v; b=v&31; r=((v<<b)|(v>>(32-b)))&M if b else v; t5=(t5+r)&M
        t2^= r if t2>v else t6^v
        t1=(t1+(t5^v))&M
    return t6,t4,t3,t5,t2,t1
S=0xA3886759
def f(d): t6,t4,t3,t5,t2,t1=crc(d,S); M=0xffffffff; return ((t6^t4)+t3)&M,((t5^t2)+t1)&M
print([hex(x) for x in f(j)],j[16:24].hex())
d[16:24]=struct.pack('>II',*f(d)); open('/tmp/w/jpcave.z64','wb').write(d)
# locate global addresses through matching code
s,e,o=0x4F0400,0x4F4000,0x4efaa0
def refs(b,n):
    hi={};r=[]
    for i in range(0,n,4):
        w=struct.unpack('>I',b[i:i+4])[0]; op=w>>26
        if op==15: hi[(w>>16)&31]=(w&0xffff)<<16
        elif op in(9,35,49,43,57) and (w>>21)&31 in hi:
            l=w&0xffff; l-=65536*(l>32767); r.append((i,(hi[(w>>21)&31]+l)&0xffffffff))
    return r
U=mask(u[s:e]);J=mask(j[o-0x200:o+(e-s)+0x200]); mp={}
for a,b,n in difflib.SequenceMatcher(None,U,J,False).get_matching_blocks():
    for k in range(n): mp[a+k]=b+k
ru=refs(u[s:e],e-s); rj=dict(refs(j[o-0x200:o+(e-s)+0x200],e-s+0x400))
from collections import Counter
C={}
for i,a in ru:
    k=mp.get(i//4)
    if k is not None and 4*k in rj: C.setdefault(a,Counter())[rj[4*k]]+=1
for a in(0x80382C30,0x80382C1C,0x8004A9E8): print(hex(a),[(hex(x),n) for x,n in C.get(a,Counter()).most_common(3)])
print([(hex(a),hex(c.most_common(1)[0][0])) for a,c in sorted(C.items()) if 0x80382b00<a<0x80382d00][:20])
