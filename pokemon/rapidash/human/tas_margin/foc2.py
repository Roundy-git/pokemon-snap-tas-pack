from focus import *
X=[]
for lock,N,q in D:
    if 'M' not in N or len(N)<3: continue
    i=N.index('M'); s,h,al,t,an=q[i]
    if an!=5: continue
    X.append((s,lock and i==0,lock and N[0]!='M',al,t))
for lo in range(-90,-10,4):
    a=[x for x in X if lo<=x[0]<lo+4]
    if a: print('%d..%d n=%d locked on middle %d, on other %d'%(lo,lo+4,len(a),sum(x[1] for x in a),sum(x[2] for x in a)),'| time locked',sorted({round(x[4]) for x in a if x[1]})[:12],'free',sorted({round(x[4]) for x in a if not x[1]})[:14])
