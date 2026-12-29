import sys,pickle,math,struct; sys.path[:0]=['/srv/bz','/tmp/w/emu']
import tr; from oracle import prun
D=pickle.load(open('/tmp/bk/r1.p','rb')); I,S,A,SF,Zf=D['I'],D['S'],D['A'],D['SF'],D['Zf']
def bell(t,n):
    s=1 if t>0 else -1; t=abs(t); n=min(n,t//8); w=[math.sin(math.pi*(i+.5)/n) for i in range(n)]; k=(t-8*n)/sum(w); q=[int(8+k*x) for x in w]; o=sorted(range(n),key=lambda i:-w[i]); i=0
    while sum(q)<t: q[o[i%n]]+=1; i+=1
    return [s*v for v in q]
def mk(k,n,m,N):
    F=SF[1:1+N]; X=bell(n,N); Y=bell(m,N); c=lambda b:[0]*((N-len(b))//2)+b+[0]*(N-len(b)-(N-len(b))//2); X,Y=c(X),c(Y)
    J=[I[f] for f in range(S,A+14)]
    for f,x,y in D['O'][k]: J[f-S]=(J[f-S][0],x,y)
    for f in range(F[0],F[-1]+1): j=max(j for j in range(N) if F[j]<=f); J[f-S]=(J[f-S][0],X[j],Y[j])
    return J
T={}; 
for (k,n,m),_ in D['g']: 
    for N in(12,16): T[f'{k}_{N}']=mk(k,n,m,N)
ph,lg=tr.run('/srv/bz/w/r1.State',S,T,'r2',t=90); K=list(ph)
for k,s in zip(K,prun([ph[k] for k in K])): v=tr.view(struct.unpack('>6f',ph[k][8:32])); print(k,s['score'],s['same'],s['clr'][:3],s['tot'][:3],[round(q,5) for q in v])
pickle.dump((T,ph),open('/tmp/bk/r2.p','wb'))
