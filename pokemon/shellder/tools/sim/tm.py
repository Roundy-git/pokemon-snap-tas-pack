from S import *
import time
X=pickle.load(open('R_b.p','rb')); c,s,v=max(X,key=lambda a:a[1]); opt(*c)
t=time.time(); [sc(v) for _ in range(300)]; print('eval ms',(time.time()-t)/.3)
r=sc(v); print(len(T_))
def view(E,tgt): d=tgt-E; return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
