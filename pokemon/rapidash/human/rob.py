from hm import *
import rs2
from multiprocessing import Pool
rs2.L.setshp.argtypes=[ct.c_double]; A5=rs2.A0[5]; PT=rs2.PATH
def tup(f):
    out=[]
    for r in pickle.load(open('hm_%s.p'%f,'rb'))[1]:
        e=evs(r)
        if e['p1'] and e['p3'] and e['p2'] and e['p2'][-1]>280:
            u=[v for v in r['ev'] if v[1]==P2 and v[2]==5][-1]; i2=int(np.argmin(np.hypot(PT[1][:,0]-u[3],PT[1][:,2]-u[4]))); out.append((e['p1'][-1],e['p3'][-1],e['p2'][-1],i2))
    return out
def sc(ev,kp,p,la,m,dy,pi):
    s1,s3,s2,i2=ev; q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=la
    tt=lambda s:A5+min(63,max(0,int((kp-s+1)/2)))
    q[5:9]=[s1-4,0,0,tt(s1)]; q[9:13]=[i2,0,0,tt(s2)]; q[13:17]=[s3-4,0,0,tt(s3)]; q[20]=q[24]=-1; q[17:20]=0
    E=rs2.eye(q); t=PT[m][[s1-4,i2,s3-4][m]]; q[3]=math.atan2(t[0]-E[0],t[2]-E[2])+dy; q[4]=pi; return rs2.score(m,q)[0]
def job(a):
    rs2.L.setshp(0.); rs2.L.setmind(0.); ev,p,la,KP,MS=a; b=(-9,)
    for kp in KP:
        for m in MS:
            for dy in np.arange(-.09,.091,.02):
                for pi in (-.045,-.02):
                    v=sc(ev,kp,p,la,m,dy,pi)
                    if v>b[0]: b=(v,kp,m,round(dy,3),pi)
    return b
if __name__=='__main__':
    T=time.time(); EV=[t for f in sys.argv[1].split(',') for t in tup(f)]; EV=EV[:int(sys.argv[2])]; sh=eval(sys.argv[3]); print(len(EV),'median',np.median(EV,axis=0)); G=[]
    ps=eval(sys.argv[4]); las=eval(sys.argv[5])
    with Pool(4) as P:
        for d1,d3,d2,di in sh:
            X=[(a+d1,b+d3,c+d2,min(i+di,90)) for a,b,c,i in EV]; J=[(x,p,la,(310,314,318),(0,1,2)) for p in ps for la in las for x in X]; O=P.map(job,J,chunksize=20); i=0
            for p in ps:
                for la in las: v=[o[0] for o in O[i:i+len(X)]]; i+=len(X); G.append((round(np.mean(v)),round(np.median(v)),round(np.percentile(v,80)),(d1,d3,d2,di),round(p,3),'lat%.2f'%(.5-.5*la),[o[2] for o in O[i-len(X):i]].count(1)))
    G.sort(key=lambda g:-g[1]); [print(*g) for g in G[:14]]; print('%.0f s'%(time.time()-T))
