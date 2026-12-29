import struct,sys
F=lambda h:struct.unpack('>f',bytes.fromhex(h))[0]
def rows(p):
    for l in open(p):
        q=l.strip().split(',')
        if len(q)<5 or not q[2]: continue
        M=[]
        for m in q[5:]:
            a=m.split(':'); t=struct.unpack('>12f',bytes.fromhex(a[3]))
            M.append(dict(id=int(a[0]),o=a[1],at=F(a[2][:8]),fl=int(a[2][8:],16),x=t[2],y=t[3],z=t[4],yaw=t[8],an=a[4],t=t))
        yield int(q[0]),int(q[1]),struct.unpack('>6f',bytes.fromhex(q[2])),F(q[3][:8]),F(q[3][8:16]),int(q[3][16:24],16),M
