import sys; I=int(sys.argv[1]); sys.argv=['x',str(I),'60']
from fin2 import *
L=pickle.load(open('reev.p','rb')); a=L[I]; hid=a[4]; v,g,t=a[5]
S=mid3(head_of(*hid),g); A,left,rr=tailrun(S,t); na=left-NJ-1
print(I,a[0],hid,g,t,'left',left,'rr',rr,'na',na,'steps so far',len(A.log),A.m.s,[round(y) for y in A.m.y],'yaw/pitch',A.yaw(),'want',a[6])
out=[]
for d in (-1,0,1):
    b=R if rr>0 else 0
    c,Q,x=aimthrow(A,1,(),na+d,b,'jump',rng,60)
    if Q is None: print(d,'none',c); continue
    e0=len(Q.ev); B=Q.copy()
    for i in range(left-(na+d)-1): B.step(0)
    print(d,round(c,1),x,'throw view',[round(q,3) for q in Q.yaw()],B.ev[-3:],B.m.s,B.m.n,'m,cp,y',round(B.z.m,4),round(B.z.cp,3),round(B.z.eye[1],1),len(B.log)); out.append((c,x,d,B.log,len(Q.log)))
pickle.dump(out,open('jt_%d.p'%I,'wb'))
