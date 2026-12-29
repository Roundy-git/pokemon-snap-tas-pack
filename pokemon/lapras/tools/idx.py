A=0x343FD;C_=0x269EC3;M32=0xffffffff
def walk(a,b,lim=400000):
    n=0
    while a!=b:
        a=(a*A+C_)&M32; n+=1
        if n>lim: return None
    return n
def adv(s,n=1):
    for _ in range(n): s=(s*A+C_)&M32
    return s
def rr(s,n): return ((s>>16)&0xffff)*n>>16
