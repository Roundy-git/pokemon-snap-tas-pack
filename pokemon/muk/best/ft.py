from sh4 import *; import random
def prof(tot,n,cap,slope,d0=0,taper=1.):
    """smooth push: ramps up by at most slope, holds, eases out; sums to tot, values below 8 are dropped"""
    s=1 if tot>=0 else -1; tot=abs(tot)
    def mk(h):
        v=[]
        for i in range(n):
            a=(i-d0+1)*slope; b=(n-i)*slope*taper; v.append(max(0,min(h,a,b)))
        return v
    lo,hi=0,cap
    for _ in range(40):
        m=(lo+hi)/2; v=mk(m); q=[round(z) if z>=8 else 0 for z in v]
        if sum(q)<tot: lo=m
        else: hi=m
    q=[round(z) if z>=8 else 0 for z in mk(hi)]; e=round(tot-sum(q)); i=n//2
    k=0
    while e and k<400:
        if q[i]>=9 and q[i]+(1 if e>0 else -1)<=cap: q[i]+=1 if e>0 else -1; e-=1 if e>0 else -1
        i+=1; k+=1
        if i>=n*3//4: i=n//4
    return [s*z for z in q],e
def shot(c,S,xs,ys,n):
    c.load(S); p0=getp(c.e)
    for i in range(n): c.step('Z',xs[i],ys[i],raw=True)
    T,pp=c.T(),c.p(); V=wview(c)
    for i in range(3): c.step('Z A',raw=True)
    for _ in range(11): c.step('Z',raw=True)
    q=getp(c.e); ch=[i for i in range(8) if q[i*0x3a0:(i+1)*0x3a0]!=p0[i*0x3a0:(i+1)*0x3a0]]
    return (T,pp,V[1],V[2],q[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None)
if __name__=='__main__':
    c=C3('ft',{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); S=pickle.load(open('Lc.p','rb'))
    for n in (52,51):
        for Sx,Sy in((-2750,-960),(-2850,-960),(-2750,-1010)):
            xs,ex=prof(Sx,n,80,12); ys,ey=prof(Sy,n,60,3); r=shot(c,S,xs,ys,n); print(n,Sx,Sy,ex,ey,max(map(abs,xs)),max(map(abs,ys)),r[0],'p%.4f'%r[1],round(r[2],4),round(r[3],4),info4(r[4])[1:3] if r[4] else None,flush=True)
    c.e.close()
