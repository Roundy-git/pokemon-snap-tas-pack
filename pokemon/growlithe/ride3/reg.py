# reg.py : all recorded rides against the simulator (average error per read, no BizHawk)
from cost import *
S=[('k4','k4','plan_m.p',150),('m5','m5f','rest_m5.p',70),('m6','m6g','none.p',50),('p4','p4','rest_p4.p',120),('k3','k3','plan_o.p',170),('q3','q3','rest_q3.p',205)]
for n,wn,f,N in S:
    r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%wn,'rb').read()); w.nrand=0; L,z=steps(w,*r[1:4]); L=(L+[(0,0,0)]*200)[:N]; RD=[x for x in pickle.load(open('reads_%s.p'%n,'rb')) if x[0]<=N and len(x[1])==3]
    T=cost((w,L,RD,sorted(range(3),key=lambda i:w.v[i].seq))); print(n,len(T),'reads, mean',round(float(np.mean(T)),3),'last 20',round(float(np.mean(T[-20:])),3))
