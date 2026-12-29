from des import *
A3=rs2.A0[3]
def sc3(s1,s3,h2,kp,p,la,m,dy,pi,L3=64):
    q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=la; tt=lambda s:A5+min(63,max(0,int((kp-s+1)/2)))
    q[5:9]=[s1-4,0,0,tt(s1)]; q[9:13]=[h2[1],0,0,A3+min(L3-1,max(0,int((kp-h2[0]+1)/2)))]; q[13:17]=[s3-4,0,0,tt(s3)]; q[20]=q[24]=-1
    E=rs2.eye(q); t=PT[m][[s1-4,h2[1],s3-4][m]]; q[3]=math.atan2(t[0]-E[0],t[2]-E[2])+dy; q[4]=pi; return rs2.score(m,q)[0]
def best3(a):
    rs2.L.setshp(0.); rs2.L.setmind(0.); s1,s3,h2,KP,p,la=a; b=(-9,)
    for kp in KP:
        pk=p+(kp-306)*.00163
        for m in (0,1,2):
            for dy in np.arange(-.32,.33,.04):
                v=sc3(s1,s3,h2,kp,pk,la,m,dy,-.03)
                if v>b[0]: b=(v,kp,m,dy,-.03)
    s=.025; rng=np.random.RandomState(0)
    for _ in range(20):
        c=(b[1],b[2],b[3]+s*(rng.rand()*2-1),b[4]+s*(rng.rand()*2-1)); v=sc3(s1,s3,h2,c[0],p+(c[0]-306)*.00163,la,*c[1:])
        if v>b[0]: b=(v,*c)
        s*=.92
    return b
