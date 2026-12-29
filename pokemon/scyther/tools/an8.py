import pickle,sys,numpy as np,bsim,math
for t in sys.argv[1:]:
    L=pickle.load(open('/tmp/sy/r8_%s.p'%t,'rb')); last=None; n=0
    A=[(l[0],[i for i in l[3] if i[1][:2]=='a0' or i[1].startswith('00') or i is l[3][-1]][-1],l[1][1]) for l in L if len(l[3])>=1]
    A=[a for a in A if a[1][0]!=L[0][3][0][0]] if L[0][3] else A
    seen=set()
    for T,i,y in A:
        if T in seen: continue
        seen.add(T)
        if n<3 or 14<n<30: print(t,T,i[1],i[2],i[3],round(y,1))
        n+=1
