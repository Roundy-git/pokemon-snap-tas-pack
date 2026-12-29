from dg import *; import collections
R=[r for f in sys.argv[2:] for r in pickle.load(open(f,'rb')) if r[2]]; q=prun([r[2] for r in R]); S=[x['score'] for x in q]
print(len(R),{x:round(100*sum(s>=x for s in S)/len(S),1) for x in(4800,4830,4860,4870,4880,4890,4900)},'max',max(S))
o=sorted(range(len(R)),key=lambda i:-S[i])
for i in o[:int(sys.argv[1])]:
    r=R[i]; l=[a for a in r[1] if a[0]==r[0]['ap']][0]; t=struct.unpack('>f',r[2][0x24:0x28])[0]; p=r[0]
    print(S[i],q[i]['same'],'t',round(t,2),'mt/cp/yaw/pit',l[1:5],{k:(round(v,4) if isinstance(v,float) else v) for k,v in p.items()},q[i]['clr'][:4],q[i]['tot'][:4])
