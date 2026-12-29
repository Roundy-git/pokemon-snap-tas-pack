import struct
d=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read()
w=lambda a:struct.unpack('>I',d[a:a+4])[0]
f=lambda a:struct.unpack('>f',d[a:a+4])[0]
W=0x7FD09BC0; V=0x802D3568-0x7ACAF8
HM=0x8031F9C0-V
P=w(HM)-V; T=w(HM+4)-V
def patch(x,z):
    n=0
    for _ in range(100):
        a=T+n*0x1c
        r=f(a)*x+f(a+4)*z+f(a+8)<=0
        ch=w(a+(0x10 if r else 0xc)); pa=w(a+(0x18 if r else 0x14))
        if pa!=0xffffffff and (pa or True) and pa<0x80000000: 
            return P+pa*0x14
        if ch==0xffffffff: return None
        n=ch
def ground(x,z):
    p=patch(x,z)
    if p is None: return None
    A,B,C,D=[f(p+4*i) for i in range(4)]
    return (A,B,C,D,hex(w(p+16)))
if __name__=='__main__':
    print(hex(w(HM)),hex(w(HM+4)),hex(P),hex(T))
    print([hex(w(T+4*i)) for i in range(14)])
    for a in (0x40dfe4,0x40e014,0x40e044,0x40e074,0x40e0a4,0x40e6a4,0x40e6d4):
        p=w(a+0x2c)-W; n=struct.unpack('>h',d[p+2:p+4])[0]; pts=w(p+8)-W
        print(hex(a),d[p],n,'dur',f(p+12),[tuple(round(f(pts+12*i+4*k),1) for k in range(3)) for i in range(n)])
    # all spawns in first block and last block
    for s,e in((0x40de34,0x40e104),(0x40e464,0x40e800)):
        for a in range(s,e,0x30):
            print(hex(a),w(a),w(a+4),[round(f(a+8+4*i),1) for i in range(3)],round(f(a+0x18),2),hex(w(a+0x2c)))
    g=0x80102cc4-W
    print([hex(w(g+4*i)) for i in range(10)])
