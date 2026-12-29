import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *; import collections
R=[r for f in sys.argv[1:] for r in pickle.load(open(f,'rb')) if r[2]]; S=[x['score'] for x in prun([r[2] for r in R])]
print(len(S),{x:round(100*sum(s>=x for s in S)/len(S),1) for x in(4800,4830,4850,4860,4870,4880,4890,4900)},'median',sorted(S)[len(S)//2])
for key in('c1','sep','zg','ap'):
    D=collections.defaultdict(list); [D[r[0][key]].append(s) for r,s in zip(R,S)]; print(key,{k:(len(v),round(sum(v)/len(v)),round(100*sum(s>=4830 for s in v)/len(v))) for k,v in sorted(D.items())})
