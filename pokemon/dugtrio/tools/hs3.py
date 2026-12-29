import sys,pickle,collections
R=[r for f in sys.argv[1:] for r in pickle.load(open(f,'rb'))]; D=collections.defaultdict(list); [D[r[0]].append(r[1]) for r in R]
for k,S in sorted(D.items(),key=lambda z:-sum(s>=4860 for s in z[1])/len(z[1])): S.sort(); print(k,len(S),'median',S[len(S)//2],[round(100*sum(s>=x for s in S)/len(S),1) for x in(4800,4830,4860,4880,4890,4900)])
