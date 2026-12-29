import sys; sys.argv=['x']; exec(open('/srv/v/f3/rl2.py').read()); w=ldw('/srv/v/w_S2.wb'); w.nrand=0; n=0
for f in sorted(glob.glob('/srv/v/pool/CK2_057*'),reverse=True)[:12]:
    o=pickle.load(open(f,'rb')); a=[tuple(x) for x in o[1]]; B=judge(w,(0,a,o[2]),(-2,0,2)); print(o[0],'->',B[0],a if n==0 else ''); n+=1
    if B[0]: pickle.dump((B[0],a,B[1],0),open('/srv/v/pool/S2F_%05d_0_%d.p'%(B[0],n),'wb'))
