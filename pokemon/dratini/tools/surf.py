import struct
R=open('/srv/me/ram.bin','rb').read(); 
def w(a): return struct.unpack_from('>I',R,a&0x7fffff)[0]
def f(a,n): return struct.unpack_from('>%df'%n,R,a&0x7fffff)
T0=w(0x8031F9C4); D=w(w(0x80366BAC)+4); W=f(D+4,3)
def at(x,z):
    x=x/100+W[0]; z=z/100+W[2]; n=T0
    while 1:
        a,b,c=f(n,3); L=a*x+b*z+c>0; P=w(n+(0x14 if L else 0x18))
        if P: q=f(P,4); return (-(q[0]*x+q[1]*z+q[3])/q[2]-W[1])*100,w(P+16)
        n=w(n+(0xc if L else 0x10))
        if not n: return None
if __name__=='__main__':
    for p in [(-5172.9,-262.7),(-5190.8,-270.4),(-5172.4,-300.9),(-5160.5,-300.4),(-5155,-259),(-5221,-311)]: print(p,at(*p) and (round(at(*p)[0]),hex(at(*p)[1])))
    ks={}
    print('x from -5500 step 20; rows z')
    for z in range(-700,120,20):
        print('%5d '%z+''.join(ks.setdefault(at(x,z) and at(x,z)[1],'abcdefghijk'[len(ks)]) for x in range(-5500,-4700,12)))
    print({hex(k or 0):v for k,v in ks.items()})
