import sys,pickle,collections
R=[r for f in sys.argv[1:] for r in pickle.load(open(f,'rb'))]; n=len(R); f=lambda S,x:sum(s>=x for s in S)/len(S)
S=[r[1] for r in R]; print(n,{x:round(100*f(S,x),2) for x in(4860,4870,4880,4890,4900,4910)})
for nm,k in(('t',lambda c:c[5]),('pitch',lambda c:round(c[3],3)),('spot',lambda c:(round(c[0],4),round(c[1],3))),('all',lambda c:tuple(round(x,4) for x in c))):
    D=collections.defaultdict(list)
    for r in R: D[k(r[0])].append(r[1])
    for a,S in sorted(D.items(),key=lambda z:(-f(z[1],4900)-.3*f(z[1],4880)))[:8]: print(nm,a,len(S),[round(100*f(S,x),1) for x in(4860,4880,4890,4900)])
