from tr import *
S0=1275
def nat(F,s=230,turn=(127,8,59),zt=143,corr=(),end=20,td=130):
    """natural run: flute at F, stick turn at F+td, zoom at F+zt, photo at F+s; corr=[(rel,x,y)]"""
    v=[]
    for f in range(S0,F+s+end):
        b=parse(L[f])[0] if f<1282 else ''; x=y=0; r=f-F
        if r==0: b='C_Down'
        if td<=r<td+turn[1]: x=turn[0]
        if r==td+turn[1]: x=turn[2]
        if r>=zt: b='Z'
        if s<=r<s+1: b='Z A'
        for c in corr:
            if c[0]==r: x,y=c[1:]
        v.append((b,x,y))
    return v
def info(p):
    k=[k for k in range(12) if struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19==143]
    E=struct.unpack('>6f',p[8:32]); return (round(struct.unpack('>f',p[0x24+24*k[0]:0x28+24*k[0]])[0],2) if k else None, p[0x23+24*k[0]] if k else None)+tuple(round(q,4) for q in E[:3])+tuple(round(math.degrees(q),3) for q in view(E))
if __name__=='__main__':
    T={f'F{F}':nat(F) for F in(1300,1301,1304,1308)}; T['F1304s232']=nat(1304,232)
    ph,lg=run('/srv/bz/w/s1275.State',S0,T,'n1',make=S0,t=115)
    for k,p in ph.items(): print(k,info(p),lg[k][-1][3])
