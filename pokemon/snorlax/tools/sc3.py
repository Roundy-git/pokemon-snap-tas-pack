from sl import *
t0=time.time(); ph=[];M=[]
for x in range(220,400,20):
    E=at_x(x)
    for t in range(16,71,3):
        for px in(20,26,32,38,44):
            for py in(38,41,44): ph.append(mk(E,None,t,px,py));M.append((x,t,px,py))
r=prun(ph); print(len(ph),time.time()-t0); pickle.dump((M,r),open('/tmp/w/sc3.p','wb'))
R=sorted(((S(a),m) for m,a in zip(M,r)),key=lambda q:-q[0][0])
for q in R[:25]: print(q)
for j,n in enumerate('x t px py'.split()):
    B={}
    for s,m in R: B[m[j]]=max(B.get(m[j],0),s[0])
    print(n,sorted(B.items()))
