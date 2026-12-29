import sys; sys.path.insert(0,'/tmp')
exec(open('/tmp/m.py').read().split("if __name")[0])
s=0x3F6B60
print([hex(w(s+4*i)) for i in range(8)])
ws=w(s)-W
print([hex(w(ws+4*i)) for i in range(4)])
for q in range(2):
    p=w(ws+4*q)-W
    if p>0 and p<len(d): print([hex(w(p+4*i)) for i in range(10)], [hex(w(p+4*i)-W) for i in range(8)])
def bs(P,n,t):
    u=t*(n-1); i=min(int(u),n-2); u-=i
    b=[(1-u)**3/6,(3*u**3-6*u*u+4)/6,(-3*u**3+3*u*u+3*u+1)/6,u**3/6]
    return [sum(b[k]*P[i+k][j] for k in range(4)) for j in range(3)]
def rd(a):
    n=struct.unpack('>h',d[a+2:a+4])[0]; p=w(a+8)-W
    return n,[[f(p+12*i+4*k) for k in range(3)] for i in range(n+2)]
for a in (0x40dfe4,0x40e014,0x40e044,0x40e074,0x40e0a4):
    p=w(a+0x2c)-W; n,P=rd(p)
    print(hex(a),n,'dur',round(f(p+12),1),[tuple(round(c,1) for c in bs(P,n,i/8)) for i in range(9)])
