from ph import *
import rs2
# real-scorer local search, front layout. c=[k,i1,i3,i2,t2,p,la,yaw,pit]; p1 rears at step i1, p3 at step i3
O3=(0x6030,0x8d30,0xba30)
def recc(c,m=1,a2=5):
    k,i1,i3,i2,t2,p,la,y,pi=c; q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=la; E=rs2.eye(q); f=lambda i,j,t,a=5:(O3[i],a,float(t),*[float(v) for v in rs2.PATH[i][int(j),:4]])
    return rec(dict(E=E,P=[f(0,i1,(k-i1)/2),f(1,i2,t2,a2),f(2,i3,(k-i3)/2)]),y,pi,O3[m])
def key(o): return o['score']+.02*(o['clr'][1]+o['clr'][2])
if __name__=='__main__':
    T=time.time(); rng=np.random.RandomState(int(sys.argv[2])); R=[r for r in pickle.load(open('u4b.p','rb')) if r[2]==1][:16]; pop=[]
    for r in R: q=r[4]; i1,i2,i3=[int(round(q[5+4*j])) for j in range(3)]; pop.append([i3+2*int(q[16]-rs2.A0[5]),i1,i3,i2,int(q[12]-rs2.A0[5]),float(rs2.PR[int(q[0])]),q[1],q[3],q[4]])
    P=sorted(zip([key(o) for o in prun([recc(c) for c in pop],n=4)],pop),key=lambda z:-z[0]); print([round(p[0]) for p in P]); ALL=list(P)
    while time.time()-T<float(sys.argv[1]):
        J=[]
        for n in range(160):
            c=list(P[int(rng.randint(min(len(P),10)))][1]); s=10**(-rng.uniform(0,1.3)); y0=c[7]
            for _ in range(rng.randint(1,4)):
                j=rng.randint(9)
                if j<4: c[j]+=int(rng.choice([-2,-1,1,2]))*(2 if j==0 else 1)
                elif j==4: c[4]=int(rng.randint(64)) if rng.rand()<.5 else int(np.clip(c[4]+rng.randint(-4,5),0,63))
                elif j==5: c[5]+=.02*s*rng.randn()
                elif j==6: c[6]=float(np.clip(c[6]+.4*s*rng.randn(),-1,1))
            c[7]+=.03*s*rng.randn(); c[8]+=.02*s*rng.randn(); c[3]=int(np.clip(c[3],55,63)); J.append(c)
        O=prun([recc(c) for c in J],n=4); ALL+=[(key(o),c) for o,c in zip(O,J)]
        U={}
        for v,c in ALL: 
            h=(c[1]//2,c[2]//2,c[3]//2,c[4]//4)
            if v>U.get(h,(0,))[0]: U[h]=(v,c)
        P=sorted(U.values(),key=lambda z:-z[0])[:12]
    print(len(ALL),[round(p[0]) for p in P])
    for p in P[:12]: print(round(p[0],1),[round(float(v),3) for v in p[1]])
    pickle.dump(ALL,open(sys.argv[3],'wb'))
