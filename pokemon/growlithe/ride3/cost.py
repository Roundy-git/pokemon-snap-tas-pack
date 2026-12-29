from feed import *
SET=[('k4','k4','plan_m.p',150),('m6','m6f','none.p',50)]; PR=((C.c_float*2)*3).in_dll(VL,'PRE'); D=[]
for n,wn,f,N in SET:
    r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%wn,'rb').read()); w.nrand=0; L,z=steps(w,*r[1:4]); L=(L+[(0,0,0)]*200)[:N]; D.append((w,L,pickle.load(open('reads_%s.p'%n,'rb')),sorted(range(3),key=lambda i:w.v[i].seq)))
def cost(d,o=[0]*9,cap=6):
    w,L,RD,od=d; q=cpw(w)
    for c,i in enumerate(od): q.v[i].x+=o[3*c]; q.v[i].z+=o[3*c+1]; q.v[i].yaw+=o[3*c+2]
    H=[[(v.x,v.z,v.yaw,v.x,v.z) for v in q.v]]; T=[]
    for u in L: wstep(q,*u); H.append([(v.x,v.z,v.yaw,PR[i][0],PR[i][1]) for i,v in enumerate(q.v)])
    for t,M in RD:
        s=0
        for c,a in enumerate(M):
            i=od[c]; A=H[t][i]; B=H[t-1][i]; s+=min(cap,min(math.hypot(a[2]-x,a[3]-y) for x,y in ((A[0],A[1]),(A[3],A[4]),(B[0],B[1]))))+20*min(min(abs((a[4]-x[2]+math.pi)%(2*math.pi)-math.pi) for x in (A,B)),.2)
        T.append(s)
    return T
if __name__=='__main__':
    LG=C.c_float.in_dll(VL,'LAGQ')
    for l in (-2,-1,-.5,0,.5,1,2,3):
        LG.value=l; T=[cost(d) for d in D]; print(l,round(sum(T[0][:85])/85,3),round(sum(T[0][:100])/100,3),round(sum(T[0])/len(T[0]),3),round(sum(T[1])/len(T[1]),3))
