from rk import *
A,B=tab('n'),tab('L'); g=lambda n,s:[(k,math.exp(-k*k/2/s/s)/sum(math.exp(-q*q/2/s/s) for q in range(-n,n+1))) for k in range(-n,n+1)]
ge,gl=g(4,1.2),g(6,3); best=[]
f=lambda T,d,L:sum(wa*wb for a,wa in ge for b,wb in gl if d+a in T and T[d+a].get(L+b)=='A')
for d in B:
    for L in range(888,1072,2): x,y=f(A,d,L),f(B,d,L); best.append((round(min(x,y),2),round(x,2),round(y,2),d,L))
best.sort(reverse=True); s=[]
for b in best:
    if all(abs(b[3]-u[3])>1 or abs(b[4]-u[4])>10 for u in s): s.append(b)
    if len(s)==10: break
print(*s,sep='\n')
for n,T in (('nolag',A),('lag',B)):
    for d in [*range(206,218),*range(256,268)]: print(n,d,''.join(T[d].get(L,'?') for L in range(888,1072,4)) if d in T else None)
