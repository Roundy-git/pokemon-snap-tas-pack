# flat floor: best score against the two directions the flyers come from (0 = straight behind L seen from the cart, 180 = from the cart)
from mg import *; import time,multiprocessing as mp
terrain(False)
def bld(q,a1,a2,D=250.,H=0.):
    h=math.sqrt(D*D-H*H); eye=(0.,H+100,-h); my=(q[0]*2-1)*math.pi; tm=.7*int(q[1]*2.99); yaw=(q[2]-.5); pit=(q[3]-.5)*1.2
    M=[('hit',tm,0.,0.,0.,my)]
    for a,r,t in ((a1,q[4],q[6]),(a2,q[5],q[7])): r=12+r*250; M.append(('pulse',t*28,r*math.sin(a),0.,r*math.cos(a),a+math.pi))
    return eye,yaw,pit,M
def job(j):
    a1,a2,D,H=j; rng=np.random.default_rng(5); B=(-1,None)
    for rs in range(3):
        Q=rng.random((250,8)); s=[score(*bld(q,a1,a2,D,H),want=0)[1] for q in Q]; i=int(np.argmax(s)); q,v=Q[i],s[i]
        for i in range(3000):
            c=np.clip(q+rng.normal(size=8)*(.25*.998**i+.002)*(rng.random(8)<.35),0,1); w=score(*bld(c,a1,a2,D,H),want=0)[1]
            if w>=v or rng.random()<math.exp((w-v)/(40*.9975**i+.01)):
                q,v=c,w
                if v>B[0]: B=(v,c.copy())
    return j,B
if __name__=='__main__':
    A=np.radians(np.arange(-180,180,30)); J=[(a,b,250.,0.) for i,a in enumerate(A) for b in A[i+1:]]; t=time.time()
    with mp.Pool(4) as p: R=p.map(job,J,1)
    pickle.dump(R,open('o3.p','wb')); print(time.time()-t); d={}
    for (a,b,_,_),(v,q) in R: d[(round(math.degrees(a)),round(math.degrees(b)))]=v
    g=list(range(-180,180,30)); print('      '+''.join('%6d'%x for x in g))
    for a in g: print('%6d'%a+''.join('%6s'%(int(d[(a,b)]) if (a,b) in d else '') for b in g))
    for k in sorted(R,key=lambda r:-r[1][0])[:4]: q=k[1][1]; print(np.degrees(k[0][:2]).round(),int(k[1][0]),'r',12+q[4]*250,12+q[5]*250)
