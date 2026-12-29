from nat import *
def bell(total,n,lo=7):
    """n stick values, smooth rise and fall, each at least lo, adding up to total exactly"""
    if total==0: return [0]*n
    s=1 if total>0 else -1; t=abs(total); assert t>=lo*n,(total,n)
    w=[math.sin(math.pi*(i+.5)/n)**2 for i in range(n)]; k=(t-lo*n)/sum(w); q=[int(lo+k*x) for x in w]; order=sorted(range(n),key=lambda i:-w[i]); r=t-sum(q)
    i=0
    while r>0: q[order[i%n]]+=1; r-=1; i+=1
    return [s*v for v in q]
def corr(start,bx,by):
    n=max(len(bx),len(by)); c=lambda b:[0]*((n-len(b))//2)+b+[0]*(n-len(b)-(n-len(b))//2); X=c(bx);Y=c(by); return [(start+i,X[i],Y[i]) for i in range(n)]
def srun(F,ut,un,ts,zt,A,B,zn,zs,s=232,yn=None):
    """ut: total units of the unzoomed turn over un frames from F+ts; zoom at zt; A,B total zoomed stick x,y over zn frames from zs"""
    return nat(F,s,turn=(0,0,0),td=10,zt=zt,corr=corr(ts,bell(ut,un),[0]*un)+corr(zs,bell(A,min(zn,abs(A)//8)),bell(B,yn or min(zn,abs(B)//8))))
