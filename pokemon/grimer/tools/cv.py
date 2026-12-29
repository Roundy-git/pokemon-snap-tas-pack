import struct
d=open('/root/w/snap.z64','rb').read()
w=lambda a:struct.unpack('>I',d[a:a+4])[0]
f=lambda a:struct.unpack('>f',d[a:a+4])[0]
fs=lambda a,n:[round(f(a+4*i),3) for i in range(n)]
V=0x80317610-0x699AC0
P=w(0x699AC0)-V;T=w(0x699AC4)-V
CP=w(0x699AC8)-V;CT=w(0x699ACC)-V
def patch(x,z,P=P,T=T):
    n=0
    while 1:
        a=T+n*0x1c
        r=f(a)*x+f(a+4)*z+f(a+8)<=0
        ch=w(a+(0x10 if r else 0xc)); pa=w(a+(0x18 if r else 0x14))
        if pa!=0xffffffff: return P+pa*0x14
        if ch==0xffffffff: return None
        n=ch
def gr(x,z,P=P,T=T):
    p=patch(x,z,P,T)
    if p is None: return (0,None,None)
    A,B,C,D=fs(p,4) if 0 else [f(p+4*i) for i in range(4)]
    return ((0 if C==0 else -(A*x+B*z+D)/C),w(p+16)>>8,C)
CV=0x802BDD00-0x6401B0
